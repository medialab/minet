# =============================================================================
# Minet CLI Help Command Unit Tests
# =============================================================================
import os
import subprocess
import sys

REPO_ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def run_minet(*args, **kwargs):
    env = {
        **os.environ,
        "PYTHONPATH": REPO_ROOT + os.pathsep + os.environ.get("PYTHONPATH", ""),
    }

    return subprocess.run(
        [sys.executable, "-m", "minet.cli", *args],
        capture_output=True,
        env=env,
        **kwargs,
    )


class TestHelp:
    def test_unknown_command_message(self):
        # an unknown subcommand is reported with a correctly spelled message
        # and a nonzero exit code, without any traceback
        r = run_minet("help", "frobnicate", input=b"")

        assert r.returncode == 1
        assert 'Unknown command "frobnicate"' in r.stderr.decode("utf-8")
        assert "Unknow command" not in r.stderr.decode("utf-8")
        assert "Traceback" not in r.stderr.decode("utf-8")
