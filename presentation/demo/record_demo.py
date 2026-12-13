"""Re-record the demo: drives the real program in a terminal and saves demo.cast.

Run from the presentation/ folder (Linux or macOS, needs: pip install pexpect):
    python demo/record_demo.py demo/demo.cast
Then rebuild demo-cast.js:
    python -c "import json; s=open('demo/demo.cast').read(); open('demo/demo-cast.js','w').write('window.DEMO_CAST = '+json.dumps(s)+';')"
"""
import json, os, random, sys, time
import pexpect

FINAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "final")
OUT = sys.argv[1]
COLS, ROWS = 116, 25
random.seed(7)
PS1 = "\\[\\e[38;5;79m\\]final\\[\\e[0m\\] \\[\\e[38;5;141m\\]$\\[\\e[0m\\] "
env = dict(os.environ, PS1=PS1, PYTHONPATH="src", TERM="xterm-256color")
if os.path.exists(f"{FINAL}/demo.csv"):
    os.remove(f"{FINAL}/demo.csv")

child = pexpect.spawn("bash", ["--norc", "--noprofile"], cwd=FINAL, env=env,
                      dimensions=(ROWS, COLS), encoding="utf-8")
events, t0 = [], time.time()

def pump(sec):
    end = time.time() + sec
    while time.time() < end:
        try:
            data = child.read_nonblocking(4096, timeout=0.02)
            events.append([round(time.time() - t0, 3), "o", data])
        except pexpect.TIMEOUT:
            pass

def type_(text, enter=True, cps=0.045):
    for ch in text:
        child.send(ch)
        pump(cps + random.uniform(0, cps))
    if enter:
        pump(0.25)
        child.send("\r")

pump(0.8)
child.send("clear\r"); pump(0.5); events.clear(); t0 = time.time()  # start on a clean screen
child.send("\r"); pump(0.3)

def marker(label):
    events.append([round(time.time() - t0, 3), "m", label])

FAST = 0.012  # comments and 'clear' are typed quickly
marker("1")
type_("# 1. Check a file with 17 deliberate errors", cps=FAST); pump(0.2)
type_("python -m budget_manager --file data/invalid_every_rule.csv check", cps=0.025); pump(5.0)
type_("echo \"exit code: $?\"", cps=0.03); pump(1.8)
type_("clear", cps=FAST); pump(0.3)

marker("2")
type_("# 2. Food's share of October spending, with a filter", cps=FAST); pump(0.2)
type_("python -m budget_manager --file data/sample_transactions.csv summary --month 2026-10 --category food", cps=0.018); pump(6.0)
type_("clear", cps=FAST); pump(0.3)

marker("3")
type_("# 3. The menu, then a decimal comma", cps=FAST); pump(0.2)
type_("python -m budget_manager --file demo.csv", cps=0.03); pump(1.4)
for answer, wait in [("1", 0.5), ("18.50", 0.4), ("", 0.3), ("food", 0.4), ("", 0.3), ("", 1.4),
                     ("2", 2.4), ("1", 0.5), ("18,50", 0.4), ("", 0.3), ("food", 0.4), ("", 0.3), ("", 4.0),
                     ("0", 1.0)]:
    type_(answer, cps=0.07); pump(wait)

child.sendline("exit"); child.close()
if os.path.exists(f"{FINAL}/demo.csv"):
    os.remove(f"{FINAL}/demo.csv")
# drop the trailing "exit" echo
while events and "exit" in events[-1][2]:
    events.pop()
# fit the slot in the talk: scale the timeline to TARGET seconds (about 1.2x, still easy to follow)
TARGET = 60.0
k = TARGET / events[-1][0] if events[-1][0] > TARGET else 1.0
events = [[round(t * k, 3), kind, data] for t, kind, data in events]
header = {"version": 2, "width": COLS, "height": ROWS, "timestamp": int(t0),
          "env": {"TERM": "xterm-256color", "SHELL": "/bin/bash"}}
with open(OUT, "w") as f:
    f.write(json.dumps(header) + "\n")
    for e in events:
        f.write(json.dumps(e) + "\n")
print(f"{len(events)} events, {events[-1][0]:.1f} s")
