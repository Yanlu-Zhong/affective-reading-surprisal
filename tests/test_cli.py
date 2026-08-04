import subprocess
import sys


def test_cli_help():
    result = subprocess.run([sys.executable, "-m", "affective_reading.cli", "--help"], capture_output=True, text=True)
    assert result.returncode == 0
    assert "demo" in result.stdout
