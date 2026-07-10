import subprocess

from .config import ROCKY_PATH


def ask_openclaw(message: str):
    cmd = [
        "docker",
        "compose",
        "run",
        "--rm",
        "openclaw-cli",
        "agent",
        "--agent",
        "main",
        "--message",
        message,
    ]

    result = subprocess.run(
        cmd,
        cwd=ROCKY_PATH,
        capture_output=True,
        text=True,
    )

    if result.returncode != 0:
        return {
            "success": False,
            "reply": result.stderr.strip(),
        }

    return {
        "success": True,
        "reply": result.stdout.strip(),
    }
