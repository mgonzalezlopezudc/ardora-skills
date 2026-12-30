"""Offline behavior checks for the skill helpers."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILLS = Path(__file__).resolve().parents[1] / ".agents/skills"
INVENTORY = SKILLS / "ardora-conformance-audit/scripts/inventory.py"
LOOKUP = SKILLS / "ardora-standards/scripts/lookup"
RUN = SKILLS / "ardora-simulation/scripts/with-ardora"


class HelperTests(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.env = {"HOME": str(self.root), "PATH": os.environ["PATH"]}

    def command(self, *args, status=0):
        result = subprocess.run(args, cwd=self.root, env=self.env, text=True, capture_output=True)
        self.assertEqual(result.returncode, status, result.stderr)
        return result

    def write(self, name, text=""):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
        return path

    def test_inventory(self):
        self.command("git", "init", "-q")
        path = "tests/protocol/ais/case with space.test"
        for name in (path, "tests/unit/other.test", "doc/other.test", "tests/unit/readme.md"):
            self.write(name)
        self.command("git", "add", ".")
        self.command("git", "-c", "user.name=Test", "-c", "user.email=test@example.org",
                     "commit", "-qm", "fixture")
        self.write("tests/unit/untracked.test")
        cmd = [sys.executable, INVENTORY]
        self.assertEqual(self.command(*cmd, "--suite", "protocol/ais").stdout.splitlines(), [path])
        self.command(*cmd, "--suite", "unknown", status=2)
        report = self.write("review.csv", "Repository path\n" + path + "\ntests/unit/other.test\n")
        self.command(*cmd, "--check", report)
        report.write_text("Repository path\n" + (path + "\n") * 2 + "other.test\n")
        errors = self.command(*cmd, "--check", report, status=1).stderr
        for reason in ("duplicate", "missing", "unexpected"):
            self.assertIn(reason, errors)

    def test_lookup_from_link_in_another_workspace(self):
        script = self.write("tools and data/ardora-skills/.agents/skills/ardora-standards/scripts/lookup",
                            LOOKUP.read_text())
        script.chmod(0o755)
        self.write("tools and data/ardora-standards/itu-r-m1371-6.pdf")
        processor = self.write("tools and data/standards-tools/bin/process-standards",
                               "#!/bin/sh\necho 'corpus=ready format=test extractor=fresh output=here'\n"
                               "echo 'fresh itu-r-m1371-6 pages=1'\n")
        processor.chmod(0o755)
        link = self.root / "skill"
        link.symlink_to(script.parent.parent)
        self.assertIn("corpus=ready", self.command(link / "scripts/lookup", "ais", "status").stdout)

    def test_supplementary_sources(self):
        self.env["ARDORA_STANDARDS_ROOT"] = str(self.root)
        text_keys = ("rfc791", "rfc1122", "rfc3561", "rfc3626", "rfc8259")
        for key in (*text_keys, "rfc9172", "rfc9173", "rfc9713", "rfc9758", "msc593"):
            identifier = "imo-msc-593-111" if key == "msc593" else key
            self.write(identifier + (".txt" if key in text_keys else ".pdf"))
            processor = self.write("processor", f"""#!/bin/sh
echo 'corpus=ready format=test extractor=fresh output=here'
echo 'fresh {identifier} pages=1'
""")
            processor.chmod(0o755)
            self.env["ARDORA_STANDARDS_PROCESSOR"] = str(processor)
            self.command(LOOKUP, key, "status")
            self.command(LOOKUP, key, "refs", "clause", "2", status=2)

    def test_batch_resolves_each_alias_and_calls_processor_once(self):
        self.env["ARDORA_STANDARDS_ROOT"] = str(self.root)
        processor = self.write("processor", """#!/bin/sh
printf '%s\\n' "$@" >> arguments
echo 'anep-87-a-v2:clause:2.1.1'
echo 'rfc791:clause:3.2'
echo 'itu-r-m1371-6:clause:A6-4.3.1.2'
""")
        processor.chmod(0o755)
        self.env["ARDORA_STANDARDS_PROCESSOR"] = str(processor)
        janus = self.write("ANEP-87 EDA V2 E.pdf")
        rfc = self.write("rfc791.txt")
        ais = self.write("itu-r-m1371-6.pdf")
        args = [LOOKUP, "check-clauses", "janus", "2.1.1", "rfc791", "3.2", "ais", "A6-4.3.1.2"]
        self.command(*args)
        base = self.root / "processed"
        self.assertEqual((self.root / "arguments").read_text().splitlines(), [
            "check-clauses", "--clause", str(janus), str(base / "janus"), "anep-87-a-v2", "2.1.1",
            "--clause", str(rfc), str(base / "rfc791"), "rfc791", "3.2",
            "--clause", str(ais), str(base / "itu-r-m1371-6"), "itu-r-m1371-6", "A6-4.3.1.2",
        ])
        self.command(*args[:-1], status=2)
        self.command(*args[:-1], "--output=other", status=2)
        processor.write_text("#!/bin/sh\necho 'corpus=ready format=test extractor=stale output=here'\n")
        self.command(*args, status=1)
        ais.unlink()
        self.assertIn("Missing source", self.command(*args, status=1).stderr)

    def test_appendix_selection_and_unsupported_references(self):
        self.env["ARDORA_STANDARDS_ROOT"] = str(self.root)
        key = "itu-radio-regulations-2024-volume-2"
        self.write(key + ".pdf")
        for count, status in [(6, 0), (5, 1)]:
            processor = self.write("processor", f"""#!/bin/sh
echo 'corpus=ready format=test extractor=fresh output=here'
echo 'partial {key} pages={count}/811'
""")
            processor.chmod(0o755)
            self.env["ARDORA_STANDARDS_PROCESSOR"] = str(processor)
            self.command(LOOKUP, "rr18", "status", status=status)
        self.command(LOOKUP, "rr18", "refs", "clause", "18", status=2)

    def test_stale_index_with_success_exit(self):
        self.env["ARDORA_STANDARDS_ROOT"] = str(self.root)
        self.write("ANEP-87 EDA V2 E.pdf")
        processor = self.write("processor", """#!/bin/sh
if [ "$1" = status ]; then
  echo 'corpus=ready format=test extractor=stale output=here'
  echo 'fresh anep-87-a-v2 pages=108'
else
  touch queried
fi
""")
        processor.chmod(0o755)
        self.env["ARDORA_STANDARDS_PROCESSOR"] = str(processor)
        self.command(LOOKUP, "janus", "get", "clause", "2.1.1", status=1)
        self.assertFalse((self.root / "queried").exists())

    def test_checkout_selects_pinned_builds(self):
        self.command("git", "init", "-q")
        self.write("bin/ardora").chmod(0o755)
        self.write("setenv", """# ARDORA_ACTIVATES_FRAMEWORKS
activate_builds () {
    export OMNETPP_ROOT=${OMNETPP_ROOT:-"$HOME/omnet-release"}
    export INET_ROOT=${INET_ROOT:-"$HOME/inet-release"}
    [[ $INET_ROOT != */incompatible ]]
}
activate_builds || return 1
""")
        common = self.root / ".git"
        st = common.stat()
        entry = dict(family="ardora", identity=f"{st.st_dev}-{st.st_ino}",
                     inet_root=str(self.root / "incompatible"))
        self.write(".config/worktree-tools/config.json", json.dumps({"repositories": {str(common): entry}}))
        self.write("scenario/.keep")
        cmd = ["bash", "-c", 'cd scenario && exec "$1" printenv OMNETPP_ROOT INET_ROOT PWD', "_", RUN]
        self.assertEqual(self.command(*cmd).stdout.splitlines(),
                         [str(self.root / d) for d in ("omnet-release", "inet-release", "scenario")])
        self.env.update(OMNETPP_ROOT="/other/omnet", INET_ROOT="/other/inet")
        self.assertEqual(self.command(*cmd).stdout.splitlines()[:2], ["/other/omnet", "/other/inet"])
        self.env["INET_ROOT"] = entry["inet_root"]
        error = self.command(RUN, "touch", "ran", status=1).stderr
        self.assertIn(self.env["OMNETPP_ROOT"], error)
        self.assertIn(self.env["INET_ROOT"], error)
        self.assertFalse((self.root / "ran").exists())

    def test_unmarked_checkout_with_framework_overrides(self):
        self.command("git", "init", "-q")
        self.write("bin/ardora").chmod(0o755)
        self.write("setenv", """_ardora_activate () {
    export OMNETPP_ROOT=${OMNETPP_ROOT:-"$HOME/omnet-release"}
}
_ardora_activate
""")
        self.assertEqual(self.command(RUN, "printenv", "OMNETPP_ROOT").stdout.strip(),
                         str(self.root / "omnet-release"))

    def test_marker_alone_requires_successful_checkout_activation(self):
        self.command("git", "init", "-q")
        self.write("bin/ardora").chmod(0o755)
        self.write("setenv", "# ARDORA_ACTIVATES_FRAMEWORKS\nreturn 1\n")
        self.write("omnetpp/setenv", 'touch "$HOME/legacy"\n')
        self.write("inet/bin/inet").chmod(0o755)
        self.write("inet/setenv")
        self.env["INET_ROOT"] = str(self.root / "inet")
        self.assertIn("activation failed", self.command(RUN, "touch", "ran", status=1).stderr)
        self.assertFalse((self.root / "legacy").exists())
        self.assertFalse((self.root / "ran").exists())

    def test_registered_dependency_and_override(self):
        self.command("git", "init", "-q")
        self.write("bin/ardora").chmod(0o755)
        self.write("omnetpp/setenv")
        self.write("setenv")
        for name in ("registered inet", "override"):
            self.write(name + "/bin/inet").chmod(0o755)
            self.write(name + "/setenv")
        common = self.root / ".git"
        st = common.stat()
        entry = dict(family="ardora", identity=f"{st.st_dev}-{st.st_ino}",
                     inet_root=str(self.root / "registered inet"))
        config = self.write(".config/worktree-tools/config.json")
        config.write_text(json.dumps({"repositories": {str(common): entry}}))
        self.assertEqual(self.command(RUN, "printenv", "INET_ROOT").stdout.strip(), entry["inet_root"])
        self.env["INET_ROOT"] = str(self.root / "override")
        self.assertEqual(self.command(RUN, "printenv", "INET_ROOT").stdout.strip(), self.env["INET_ROOT"])
        del self.env["INET_ROOT"]
        entry["identity"] = "stale"
        config.write_text(json.dumps({"repositories": {str(common): entry}}))
        self.assertIn("Stale ARDORA", self.command(RUN, "true", status=1).stderr)

    def test_stale_root_and_deliberate_selection(self):
        self.command("git", "init", "-q")
        for prefix in ("", "other/"):
            self.write(prefix + "bin/ardora").chmod(0o755)
            self.write(prefix + "setenv", 'export ACTUAL="$PWD"\n')
        self.write("omnetpp/setenv", 'touch "$HOME/activated"\n')
        self.write("framework/setenv")
        self.write("framework/bin/inet").chmod(0o755)
        other = self.root / "other"
        self.env.update(ARDORA_ROOT=str(other), INET_ROOT=str(self.root / "framework"))
        error = self.command(RUN, "true", status=1).stderr
        self.assertIn(str(other), error)
        self.assertIn("current checkout is " + str(self.root), error)
        self.assertFalse((self.root / "activated").exists())
        self.assertEqual(self.command(RUN, "--root", other, "printenv", "ACTUAL").stdout.strip(), str(other))
        self.assertEqual(self.command(RUN, "--root", self.root, "printenv", "ARDORA_ROOT").stdout.strip(),
                         str(self.root))
        (self.root / "alias").symlink_to(self.root)
        self.env["ARDORA_ROOT"] = str(self.root / "alias")
        self.assertEqual(self.command(RUN, "printenv", "ACTUAL").stdout.strip(), str(self.root))

    def test_environment_and_exit_code(self):
        for name, tool in (("app", "ardora"), ("framework", "inet")):
            self.write(name + "/bin/" + tool).chmod(0o755)
        self.write("omnetpp/setenv", 'export STEPS=omnet\n')
        self.write("framework/setenv", 'export STEPS="$STEPS inet"\n')
        self.write("app/setenv", 'export STEPS="$STEPS ardora"\n')
        self.env.update(ARDORA_ROOT="app", INET_ROOT="framework")
        result = self.command(RUN, "bash", "-c", 'echo "$STEPS"; pwd; echo "$1"; exit 7',
                              "_", "two words", status=7)
        self.assertEqual(result.stdout.splitlines(), ["omnet inet ardora", str(self.root), "two words"])
