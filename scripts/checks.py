"""Run the assignment checks in order and preserve the output of each command."""

import os
import platform
import shlex
import subprocess
import sys
from importlib.metadata import version
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / os.environ.get("CHECKS_REPORT", "reports/after/checks.md")

CHECKS = [
    ("1. Форматирование", ["black", "--check", "--diff", "."]),
    ("2. Стиль и ошибки", ["flake8", "--extend-ignore=CCR001", "src"]),
    (
        "3. Когнитивная сложность",
        ["flake8", "--select=CCR001", "--max-cognitive-complexity=7", "src"],
    ),
    ("4. Типизация", ["pyrefly", "check", "--config", "pyrefly.toml"]),
    ("5. Мёртвый код", ["vulture", "src", "vulture_whitelist.py"]),
    ("6. Безопасность", ["bandit", "-r", "src"]),
    ("7. Тесты Python и интеграция с Java", ["pytest", "-q", "-rA"]),
    (
        "8. Дополнительный поиск мёртвого кода в тестах",
        ["vulture", "tests", "tests_whitelist.py"],
    ),
    (
        "9. Дополнительная проверка безопасности тестов",
        ["bandit", "-r", "tests", "-b", "reports/bandit-tests-reviewed.json"],
    ),
]


def main() -> int:
    packages = (
        "black",
        "flake8",
        "flake8-cognitive-complexity",
        "pyrefly",
        "vulture",
        "bandit",
        "pytest",
    )
    versions = ", ".join(f"{p} {version(p)}" for p in packages)
    environment = f"Python {platform.python_version()}, {platform.system()}"
    run = "Локальный запуск"
    if "GITHUB_RUN_ID" in os.environ:
        run = f"GitHub Actions {os.environ['GITHUB_RUN_ID']}, commit {os.environ['GITHUB_SHA']}"
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, NO_COLOR="1", PY_COLORS="0", PYREFLY_COLOR="never")
    with REPORT.open("w", encoding="utf-8") as report:
        report.write(f"# Результаты проверок\n\n{run}. {environment}.\n\n{versions}.\n")
        for title, command in CHECKS:
            print(f"\n{title}\n$ {shlex.join(command)}", flush=True)
            result = subprocess.run(
                command,
                cwd=ROOT,
                env=env,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                errors="replace",
            )
            output = result.stdout.replace(str(ROOT) + os.sep, "")
            print(output, end="", flush=True)
            report.write(
                f"\n## {title}\n\n`{shlex.join(command)}`\n\n"
                f"Код возврата **{result.returncode}**.\n\n"
            )
            if output.strip():
                report.write(f"\n~~~~text\n{output.rstrip()}\n~~~~\n")
            else:
                report.write("Команда завершилась без сообщений.\n")
            report.flush()
            if result.returncode:
                return result.returncode
        report.write(f"\nУспешно завершены все {len(CHECKS)} проверок.\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
