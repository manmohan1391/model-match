"""Grade the raw model answers with code. Written before any model saw the tasks."""
import json, re, sqlite3, subprocess, sys, tempfile
from pathlib import Path

def block(t, lang):
    m = re.findall(r"```" + lang + r"\s*\n(.*?)```", t, re.S | re.I); return re.sub(r"(?m)^  ", "", m[0]) if m and all(l.startswith("  ") or not l.strip() for l in m[0].splitlines()) else (m[0] if m else "")
CASES = [([], []), ([(1, 3), (2, 5)], [(1, 5)]), ([(1, 3), (3, 4)], [(1, 4)]), ([(5, 7), (1, 2)], [(1, 2), (5, 7)]), ([(1, 10), (2, 3), (4, 5)], [(1, 10)]), ([(8, 9), (1, 4), (3, 6), (6, 7)], [(1, 7), (8, 9)]), ([(2, 2)], [(2, 2)])]
def t1(t):
    code = block(t, "python")
    if not code: return False, "no code block"
    test = code + f"\nfor a,e in {CASES!r}:\n    b=list(a); r=merge_slots(a)\n    assert list(r)==e,(a,r,e)\n    assert a==b,'changed input'\nprint('OK')\n"
    with tempfile.TemporaryDirectory() as d:
        Path(d, "t.py").write_text(test)
        try: r = subprocess.run([sys.executable, "-I", "t.py"], cwd=d, capture_output=True, text=True, timeout=10)
        except subprocess.TimeoutExpired: return False, "timeout"
    return r.stdout.strip().endswith("OK"), r.stderr.strip()[-150:]
ROWS = [(1, "Ravi", "CSE", 90), (2, "Anu", "CSE", 85), (3, "Zoya", "CSE", 85), (4, "Om", "CSE", 70), (5, "Lata", "ECE", 60), (6, "Moe", "ECE", 60), (7, "Nia", "ME", 75), (8, "Ira", "ME", None), (9, "Tom", "CE", 88), (10, "Uma", "CE", 88), (11, "Raj", "CE", 40), (12, "Bo", "CE", None)]
def t2(t):
    q = block(t, "sql")
    if not q: return False, "no sql block"
    c = sqlite3.connect(":memory:"); c.execute("create table students(id integer, name text, branch text, marks integer)"); c.executemany("insert into students values(?,?,?,?)", ROWS)
    try: r = c.execute(q.strip().rstrip(";")).fetchall()
    except Exception as e: return False, repr(e)[:150]
    return r == [("CE", "Raj", 40), ("CSE", "Anu", 85), ("CSE", "Zoya", 85)], str(r)
def t3(t):
    m = re.findall(r"ANSWER3:[\s*$]*([\d/ ]+)", t); return bool(m) and m[-1].replace(" ", "") == "125/1296", m[-1].strip() if m else "missing"
def t4(t):
    m = re.findall(r"<summary>(.*?)</summary>", t, re.S)
    if not m: return False, "missing"
    s = " ".join(m[-1].split()); S = [x for x in re.split(r"(?<=[.!?])\s+", s) if x]; n = [len(x.split()) for x in S]; W = re.findall(r"[a-z]+", s.lower())
    return len(S) == 3 and all(8 <= x <= 12 for x in n) and {"glucose", "mitochondria"} <= set(W) and "energy" not in W and W[-1] == "cells", f"{n} {s}"
def t5(t):
    m = re.findall(r"ANSWER5:[\s*]*([A-Za-z, ]+)", t); a = [x.strip() for x in m[-1].split(",")] if m else []
    return a == ["Asha", "Bilal", "Farhan", "Esha", "Chitra", "Dev"], ", ".join(a) or "missing"
T = [t1, t2, t3, t4, t5]
def answers_from_claude_log(path):  # used on our own session logs; answers.json is the cleaned copy
    return answers(path)
def answers(path):
    ids, out, used = {}, {}, {}
    for x in json.load(open(path)):
        c = (x.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_use" and b["name"] in ("Agent", "Task"): ids[b["id"]] = b["input"].get("model"); used[b["input"].get("model")] = b["input"]["prompt"]
            if b.get("type") == "tool_result" and b.get("tool_use_id") in ids: v = b.get("content"); out[ids[b["tool_use_id"]]] = v if isinstance(v, str) else "\n".join(i.get("text", "") for i in v)
    return out, used
if __name__ == "__main__":
    A = json.load(open(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("answers.json")))
    for p, out in A.items():
        print("##", p)
        for m in ("haiku", "sonnet", "opus"):
            r = [f(out.get(m, "")) for f in T]; print(m, " ".join("PASS" if a else "FAIL" for a, _ in r)); [print("    task", i + 1, d) for i, (a, d) in enumerate(r) if not a]
