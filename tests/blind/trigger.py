#!/usr/bin/env python3
"""Trigger test of a SKILL.md, without touching the live skill: trigger.py <skill dir> <label> [zh en ja…]
Each question in trigger-questions.tsv (language, T = should trigger / N = should not, question) runs once in a fresh
headless `claude -p --setting-sources project` (so only <skill dir>, copied in as the project skill "display", is
loaded; no user skills) with trigger-ctx.<language> as the Discord bot's context, at most 3 turns, no Bash; it counts
whether the skill is invoked. Writes result-<label>.tsv next to this file. Uses subscription usage (one short
conversation per question). Compare two SKILL.md versions with two labels; one run per question is noisy."""
import json, os, subprocess, sys, tempfile, shutil, concurrent.futures as cf
here = os.path.dirname(os.path.abspath(__file__))
skill, label = sys.argv[1], sys.argv[2]
langs = sys.argv[3:] or ["zh", "en"]
rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(here, "trigger-questions.tsv"), encoding="utf-8") if l.strip()]
rows = [r for r in rows if r[0] in langs]
def one(r):
    lang, want, q = r[0], r[1], r[2].replace("\\n", "\n")
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, ".claude", "skills"))
        shutil.copytree(skill, os.path.join(d, ".claude", "skills", "display"))
        cmd = ["claude", "-p", "--setting-sources", "project", "--output-format", "stream-json", "--verbose",
               "--max-turns", "3", "--disallowedTools", "Bash,Write,Edit,WebFetch,WebSearch,Agent",
               "--append-system-prompt", open(os.path.join(here, "trigger-ctx." + lang), encoding="utf-8").read(), q]
        try:
            out = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=300).stdout
        except subprocess.TimeoutExpired:
            return lang, want, None, q
    hit = False
    for line in out.splitlines():
        try:
            m = json.loads(line)
        except ValueError:
            continue
        for c in ((m.get("message") or {}).get("content") or []) if m.get("type") == "assistant" else []:
            if isinstance(c, dict) and c.get("type") == "tool_use":
                i = c.get("input") or {}
                if (c.get("name") == "Skill" and "display" in str(i.get("skill", ""))) or "skills/display" in json.dumps(i):
                    hit = True
    return lang, want, hit, q
with cf.ThreadPoolExecutor(3) as ex:
    res = list(ex.map(one, rows))
with open(os.path.join(here, "result-%s.tsv" % label), "w", encoding="utf-8") as f:
    for lang, want, hit, q in res:
        f.write("%s\t%s\t%s\t%s\n" % (lang, want, {True: "hit", False: "miss", None: "timeout"}[hit], q.replace("\n", " ")))
for lang in langs:
    for want in "TN":
        rs = [x for x in res if x[0] == lang and x[1] == want]
        ran = [x for x in rs if x[2] is not None]  # a timeout is neither: said apart, not counted
        print("%s %s %s: %d/%d triggered%s" % (label, lang, want, sum(1 for x in ran if x[2]), len(ran),
                                              ", %d timed out" % (len(rs) - len(ran)) if len(rs) > len(ran) else ""))
