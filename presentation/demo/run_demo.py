"""One-key live demo: press Enter to run each step with the real program.

Start it BEFORE the presentation, from the repository folder:
    python presentation/demo/run_demo.py
It waits on a title screen. During the demo, press Enter to go to the next step.
Works on Windows, macOS and Linux (needs pandas: pip install -r final/requirements.txt).
"""
import os
import subprocess
import sys
from pathlib import Path

FINAL = Path(__file__).resolve().parents[2] / "final"
ENV = dict(os.environ, PYTHONPATH=str(FINAL / "src"))
TEAL, VIOLET, DIM, BOLD, RESET = "\033[38;5;79m", "\033[38;5;141m", "\033[2m", "\033[1m", "\033[0m"
if os.name == "nt":
    os.system("")  # turn on colours in the Windows terminal

STEPS = [
    ("1/3  Check a file with 17 deliberate errors",
     ["--file", "data/invalid_every_rule.csv", "check"]),
    ("2/3  Food's share of October spending, with a filter",
     ["--file", "data/sample_transactions.csv", "summary", "--month", "2026-10", "--category", "food"]),
    ("3/3  The menu: add 18.50 food, list it (2), then try 18,50, then quit (0)",
     ["--file", "demo.csv"]),
]


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def wait(text):
    try:
        input(f"\n{DIM}{text}{RESET}")
    except (EOFError, KeyboardInterrupt):
        print()
        sys.exit(0)


def main():
    (FINAL / "demo.csv").unlink(missing_ok=True)  # the menu always starts with an empty ledger
    clear()
    print(f"\n\n   {BOLD}Budget Manager · final group version{RESET}\n   {DIM}live demo, 3 steps{RESET}")
    wait("   Press Enter to start")
    for title, args in STEPS:
        clear()
        print(f"{VIOLET}# {title}{RESET}")
        print(f"{TEAL}final ${RESET} python -m budget_manager {' '.join(args)}")
        code = subprocess.call([sys.executable, "-m", "budget_manager", *args], cwd=FINAL, env=ENV)
        print(f"{DIM}(exit code {code}){RESET}")
        wait("Press Enter for the next step" if title != STEPS[-1][0] else "Done. Press Enter, then switch back to the slides")
    (FINAL / "demo.csv").unlink(missing_ok=True)
    clear()


if __name__ == "__main__":
    main()
