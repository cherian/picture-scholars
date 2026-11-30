#!/usr/bin/env python3
"""Publish orchestration tests; all fixtures stay under publish/.

No real Wrangler or remote Mac is contacted. Real rsync mirrors local fixtures
and, with PUBLISH_TEST_STALL=1, tests a silent SSH transport's 60-second timeout.
"""
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest


HERE = Path(__file__).resolve().parent
REAL_RSYNC = shutil.which("rsync")


class PublishTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix=".publish test-", dir=HERE)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.pub = self.root / "publish"
        self.bin = self.root / "bin"
        self.pub.mkdir()
        self.bin.mkdir()
        self.log = self.root / "calls.jsonl"
        self.dest = self.root / "School"
        self.dest.mkdir()
        (self.dest / "old.txt").write_text("previous build")
        for name in ("push.sh", "deploy-web.sh", "rsync-ssh.py"):
            if (HERE / name).exists():
                shutil.copy2(HERE / name, self.pub / name)
        # Tests start from preview whatever the real target is; production tests set it themselves.
        (self.pub / "web-target").write_text("preview\n")
        self.env = dict(os.environ, PATH=str(self.bin) + os.pathsep + os.environ["PATH"],
                        PUBLISH_TEST_LOG=str(self.log), PUSH_DEST=str(self.dest) + "/",
                        PUBLISH_TEST_RSYNC=REAL_RSYNC or "", PUBLISH_TEST_FAIL="",
                        PUBLISH_TEST_SSH="")
        builder = '''import json, os, pathlib, sys
name = pathlib.Path(__file__).stem
with open(os.environ["PUBLISH_TEST_LOG"], "a") as log:
    log.write(json.dumps({"name": name, "args": sys.argv[1:], "cwd": os.getcwd()}) + "\\n")
if os.environ.get("PUBLISH_TEST_FAIL") == name:
    sys.exit(23)
if name.startswith("build-"):
    out = pathlib.Path(__file__).parent / ("web" if name == "build-web" else "out")
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(name)
    if name == "build-kid":
        (out / ".kid-build").write_text("kid build")
'''
        for name in ("build-web.py", "check-web.py", "build-kid.py", "check-out.py"):
            (self.pub / name).write_text(builder)
        boundary = '''#!/usr/bin/env python3
import json, os, pathlib, subprocess, sys, time
name = pathlib.Path(__file__).name
call = {"name": name, "args": sys.argv[1:], "cwd": os.getcwd(), "pid": os.getpid()}
if name == "wrangler":
    # Record presence only: never write environment token values to test output.
    call["token_environment"] = {key: key in os.environ for key in ("CLOUDFLARE_API_TOKEN", "CF_API_TOKEN")}
with open(os.environ["PUBLISH_TEST_LOG"], "a") as log:
    log.write(json.dumps(call) + "\\n")
if os.environ.get("PUBLISH_TEST_FAIL") == name:
    sys.exit(23)
if name == "rsync":
    os.execv(os.environ["PUBLISH_TEST_RSYNC"], ["rsync", *sys.argv[1:]])
if name == "ssh":
    mode = os.environ.get("PUBLISH_TEST_SSH")
    if mode == "local-server":
        command = sys.argv[sys.argv.index("rsync"):]
        command[0] = os.environ["PUBLISH_TEST_RSYNC"]
        os.execv("/bin/sh", ["sh", "-c", " ".join(command)])
    if mode == "greet":
        os.write(1, b"first")
        time.sleep(0.4)
        os.write(1, b"last")
        sys.exit(0)
    if mode == "stall-child":
        child = subprocess.Popen([sys.executable, "-c", "import time;time.sleep(600)"])
        with open(os.environ["PUBLISH_TEST_LOG"], "a") as log:
            log.write(json.dumps({"name": "ssh-child", "pid": child.pid}) + "\\n")
    if mode in ("stall", "stall-child"):
        time.sleep(600)
    print("unreachable test transport", file=sys.stderr)
    sys.exit(255)
'''
        for name in ("wrangler", "rsync", "ssh"):
            path = self.bin / name
            path.write_text(boundary)
            path.chmod(0o755)

    def run_script(self, script, *args, cwd=None, timeout=15):
        # A process group also lets the stalled-transport test remove its sleeper.
        proc = subprocess.Popen(["bash", str(self.pub / script), *args],
                                cwd=cwd or self.root, env=self.env,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, start_new_session=True)
        try:
            output, _ = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            os.killpg(proc.pid, signal.SIGKILL)
            output, _ = proc.communicate()
            self.fail(f"{script} did not finish within {timeout}s:\n{output}")
        finally:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        return proc.returncode, output

    def calls(self):
        return [json.loads(line) for line in self.log.read_text().splitlines()] if self.log.exists() else []

    def names(self):
        return [call["name"] for call in self.calls()]

    def clear_calls(self):
        self.log.unlink(missing_ok=True)

    def assert_deploy(self, branch):
        calls = [call for call in self.calls() if call["name"] == "wrangler"]
        self.assertEqual(len(calls), 1, self.calls())
        self.assertEqual(calls[0]["args"], ["pages", "deploy", str(self.pub / "web"),
                         "--project-name", "picture-scholars", "--branch", branch])

    def test_deploy_uses_absolute_upload_path_from_root_and_publish(self):
        for cwd in (self.root, self.pub):
            with self.subTest(cwd=cwd):
                self.clear_calls()
                code, output = self.run_script("deploy-web.sh", cwd=cwd)
                self.assertEqual(code, 0, output)
                self.assertEqual(self.names(), ["build-web", "check-web", "wrangler"])
                self.assert_deploy("preview")

    def test_deploy_reads_production_target_and_accepts_explicit_override(self):
        for target, args in (("production", ()), ("preview", ("--production",))):
            with self.subTest(target=target, args=args):
                self.clear_calls()
                (self.pub / "web-target").write_text(target + "\n")
                code, output = self.run_script("deploy-web.sh", *args)
                self.assertEqual(code, 0, output)
                self.assert_deploy("main")

    def test_deploy_removes_environment_api_tokens_before_wrangler(self):
        self.env["CLOUDFLARE_API_TOKEN"] = "dummy-cloudflare-token-for-test"
        self.env["CF_API_TOKEN"] = "dummy-cf-token-for-test"
        code, output = self.run_script("deploy-web.sh")
        self.assertEqual(code, 0, output)
        self.assert_deploy("preview")
        wrangler = next(call for call in self.calls() if call["name"] == "wrangler")
        self.assertEqual(wrangler["token_environment"],
                         {"CLOUDFLARE_API_TOKEN": False, "CF_API_TOKEN": False})

    def test_deploy_dry_run_builds_and_checks_without_wrangler(self):
        for flag in ("--dry-run", "-n"):
            with self.subTest(flag=flag):
                self.clear_calls()
                code, output = self.run_script("deploy-web.sh", flag)
                self.assertEqual(code, 0, output)
                self.assertEqual(self.names(), ["build-web", "check-web"])
                self.assertIn("preview", output)
                self.assertIn(str(self.pub / "web"), output)

    def test_deploy_rejects_bad_target_and_unknown_arguments(self):
        for target, args in (("unapproved", ()), ("preview", ("--unknown",))):
            with self.subTest(target=target, args=args):
                self.clear_calls()
                (self.pub / "web-target").write_text(target + "\n")
                code, output = self.run_script("deploy-web.sh", *args)
                self.assertNotEqual(code, 0, output)
                self.assertEqual(self.calls(), [])

    def test_deploy_never_uploads_after_build_or_check_failure(self):
        for step, expected in (("build-web", ["build-web"]),
                               ("check-web", ["build-web", "check-web"])):
            with self.subTest(step=step):
                self.clear_calls()
                self.env["PUBLISH_TEST_FAIL"] = step
                code, output = self.run_script("deploy-web.sh")
                self.assertNotEqual(code, 0, output)
                self.assertEqual(self.names(), expected)

    @unittest.skipUnless(REAL_RSYNC, "rsync is required for local mirror checks")
    def test_push_publishes_web_before_mirroring_kid_files(self):
        code, output = self.run_script("push.sh")
        self.assertEqual(code, 0, output)
        self.assertEqual(self.names(), ["build-web", "check-web", "wrangler",
                                       "build-kid", "check-out", "rsync"])
        self.assert_deploy("preview")
        self.assertEqual((self.dest / "index.html").read_text(), "build-kid")
        self.assertFalse((self.dest / "old.txt").exists())
        self.assertFalse((self.dest / ".kid-build").exists())
        args = self.calls()[-1]["args"]
        self.assertIn("--timeout=60", args)
        ssh = args[args.index("-e") + 1]
        for option in ("ConnectTimeout=10", "ServerAliveInterval=15", "ServerAliveCountMax=4"):
            self.assertIn(option, ssh)

    @unittest.skipUnless(REAL_RSYNC, "rsync is required for local mirror checks")
    def test_push_honours_production_target(self):
        (self.pub / "web-target").write_text("production\n")
        code, output = self.run_script("push.sh")
        self.assertEqual(code, 0, output)
        self.assert_deploy("main")

    @unittest.skipUnless(REAL_RSYNC, "rsync is required for transport checks")
    def test_ssh_wrapper_transports_a_real_rsync_protocol_to_local_server(self):
        self.env["PUSH_DEST"] = "local-test.invalid:" + str(self.dest) + "/"
        self.env["PUBLISH_TEST_SSH"] = "local-server"
        code, output = self.run_script("push.sh")
        self.assertEqual(code, 0, output)
        self.assert_deploy("preview")
        self.assertEqual((self.dest / "index.html").read_text(), "build-kid")
        self.assertFalse((self.dest / "old.txt").exists())
        self.assertFalse((self.dest / ".kid-build").exists())

    @unittest.skipUnless(REAL_RSYNC, "rsync is required for local mirror checks")
    def test_push_dry_run_leaves_local_destination_untouched_and_never_uploads(self):
        for flag in ("--dry-run", "-n"):
            with self.subTest(flag=flag):
                self.clear_calls()
                code, output = self.run_script("push.sh", flag)
                self.assertEqual(code, 0, output)
                self.assertEqual(self.names(), ["build-web", "check-web", "build-kid", "check-out", "rsync"])
                self.assertTrue((self.dest / "old.txt").exists())
                self.assertFalse((self.dest / "index.html").exists())

    @unittest.skipUnless(REAL_RSYNC, "rsync is required for local mirror checks")
    def test_push_each_failed_build_or_check_skips_only_its_target(self):
        for step in ("build-web", "check-web", "build-kid", "check-out"):
            with self.subTest(step=step):
                self.clear_calls()
                self.env["PUBLISH_TEST_FAIL"] = step
                code, output = self.run_script("push.sh")
                self.assertNotEqual(code, 0, output)
                is_web = step.endswith("web")
                self.assertEqual("wrangler" in self.names(), not is_web, self.names())
                self.assertEqual("rsync" in self.names(), is_web, self.names())
                self.assertIn("web" if is_web else "kid", output.lower())

    @unittest.skipUnless(REAL_RSYNC, "rsync is required for local mirror checks")
    def test_push_deploy_or_rsync_failure_does_not_skip_the_other_target(self):
        for step in ("wrangler", "rsync"):
            with self.subTest(step=step):
                self.clear_calls()
                self.env["PUBLISH_TEST_FAIL"] = step
                code, output = self.run_script("push.sh")
                self.assertNotEqual(code, 0, output)
                self.assertEqual(self.names(), ["build-web", "check-web", "wrangler",
                                               "build-kid", "check-out", "rsync"])
                self.assertIn("web" if step == "wrangler" else "kid", output.lower())

    def test_push_unsafe_delete_destination_skips_only_kid_publish(self):
        self.env["PUSH_DEST"] = str(self.root) + "/"
        code, output = self.run_script("push.sh")
        self.assertNotEqual(code, 0, output)
        self.assert_deploy("preview")
        self.assertNotIn("rsync", self.names())
        self.assertTrue((self.dest / "old.txt").exists())

    def test_push_rejects_unknown_argument_without_publishing(self):
        code, output = self.run_script("push.sh", "--unknown")
        self.assertNotEqual(code, 0, output)
        self.assertEqual(self.calls(), [])

    def test_push_without_private_config_never_uses_inherited_host(self):
        self.env.pop('PUSH_DEST')
        self.env['HER_MAC'] = 'inherited-host.invalid'
        code, output = self.run_script('push.sh', '--dry-run')
        self.assertNotEqual(code, 0, output)
        self.assertIn('private/config.env', output)
        self.assertEqual(self.names(), ['build-web', 'check-web'])

    def test_push_without_configured_host_refuses_kid_publish(self):
        self.env.pop('PUSH_DEST')
        private = self.root / 'private'
        private.mkdir()
        (private / 'config.env').write_text('HER_MAC=""\n')
        code, output = self.run_script('push.sh', '--dry-run')
        self.assertNotEqual(code, 0, output)
        self.assertIn('Set HER_MAC', output)
        self.assertEqual(self.names(), ['build-web', 'check-web'])

    @unittest.skipUnless(REAL_RSYNC, 'rsync is required for transport checks')
    def test_push_reads_host_from_private_config(self):
        self.env.pop('PUSH_DEST')
        self.env['HER_MAC'] = 'inherited-host.invalid'
        private = self.root / 'private'
        private.mkdir()
        (private / 'config.env').write_text('HER_MAC="kid-test.invalid"\n')
        code, output = self.run_script('push.sh', '--dry-run')
        # The test SSH endpoint refuses the connection, after recording the host.
        self.assertNotEqual(code, 0, output)
        rsync = next(call for call in self.calls() if call['name'] == 'rsync')
        self.assertEqual(rsync['args'][-1], 'kid-test.invalid:/Users/Shared/School/')
        self.assertNotIn('inherited-host.invalid', rsync['args'][-1])

    @unittest.skipUnless(REAL_RSYNC, "rsync is required for transport checks")
    def test_unreachable_transport_fails_after_web_and_reports_kid_failure(self):
        self.env["PUSH_DEST"] = "test-unreachable.invalid:/School/"
        code, output = self.run_script("push.sh")
        self.assertNotEqual(code, 0, output)
        self.assert_deploy("preview")
        self.assertLess(self.names().index("wrangler"), self.names().index("ssh"))
        self.assertIn("unreachable test transport", output)
        self.assertIn("kid", output.lower())
        ssh = next(call["args"] for call in self.calls() if call["name"] == "ssh")
        for option in ("ConnectTimeout=10", "ServerAliveInterval=15", "ServerAliveCountMax=4"):
            self.assertIn(option, ssh)

    def run_transport(self, startup_timeout):
        return subprocess.run([sys.executable, "-c",
            "import runpy,sys; sys.exit(runpy.run_path(sys.argv[1])['run_ssh']([], startup_timeout=float(sys.argv[2])))",
            str(self.pub / "rsync-ssh.py"), str(startup_timeout)],
            env=self.env, capture_output=True, text=True, timeout=5)

    def assert_process_gone(self, pid):
        for _ in range(20):
            try:
                os.kill(pid, 0)
            except ProcessLookupError:
                return
            # A terminated descendant may briefly remain as an adopted zombie.
            state = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True, text=True).stdout.strip()
            if not state or state.startswith("Z"):
                return
            time.sleep(0.05)
        self.fail(f"transport process {pid} is still running")

    def test_ssh_startup_bound_does_not_limit_transfer_duration_after_greeting(self):
        self.env["PUBLISH_TEST_SSH"] = "greet"
        result = self.run_transport(0.2)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "firstlast")

    def test_ssh_startup_timeout_cleans_up_child_process_group(self):
        self.env["PUBLISH_TEST_SSH"] = "stall-child"
        result = self.run_transport(0.2)
        self.assertEqual(result.returncode, 124, result.stderr)
        self.assertIn("timeout", result.stderr.lower())
        self.assertEqual(self.names(), ["ssh", "ssh-child"])
        for call in self.calls():
            self.assert_process_gone(call["pid"])

    def test_ssh_early_exit_preserves_failure_status(self):
        result = self.run_transport(2)
        self.assertEqual(result.returncode, 255, result.stderr)
        self.assertIn("unreachable test transport", result.stderr)

    @unittest.skipUnless(REAL_RSYNC and os.environ.get("PUBLISH_TEST_STALL") == "1",
                         "set PUBLISH_TEST_STALL=1 to run the real 60-second rsync timeout check")
    def test_stalled_transport_times_out_within_70_seconds_after_web(self):
        self.env["PUSH_DEST"] = "test-stalled.invalid:/School/"
        self.env["PUBLISH_TEST_SSH"] = "stall"
        start = time.monotonic()
        code, output = self.run_script("push.sh", timeout=70)
        elapsed = time.monotonic() - start
        self.assertNotEqual(code, 0, output)
        self.assertLess(elapsed, 70)
        self.assertGreater(elapsed, 50, "must exercise the real rsync timeout")
        self.assert_deploy("preview")
        self.assertLess(self.names().index("wrangler"), self.names().index("ssh"))
        self.assertIn("timeout", output.lower())
        self.assertIn("kid", output.lower())
        print(f"Stalled local transport exited after {elapsed:.1f}s")


if __name__ == "__main__":
    unittest.main(verbosity=2)
