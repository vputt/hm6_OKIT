import os
import shlex
import subprocess
import sys
from pathlib import Path


def main() -> int:
    name, *command = sys.argv[1:]
    result = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    print(result.stdout, end="")

    report = Path(os.environ["CI_REPORT"])
    with report.open("a", encoding="utf-8") as output:
        output.write(f"## {name}\n\n")
        output.write(f"Команда: `{shlex.join(command)}`\n\n")
        output.write("```text\n")
        output.write(result.stdout)
        if not result.stdout.endswith("\n"):
            output.write("\n")
        output.write(f"```\n\nКод возврата: **{result.returncode}**\n\n")

    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
