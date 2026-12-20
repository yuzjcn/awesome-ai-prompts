#!/usr/bin/env python3
"""检索本地提示词库。用法: python3 search.py <关键词...> | --show <序号> | --own"""
import json, sys, os
path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "prompts.json")
prompts = json.load(open(path, encoding="utf-8"))["prompts"]
args = sys.argv[1:]
if args and args[0] == "--show":
    p = prompts[int(args[1])]
    print(p["title"], "|", p["source"], "|", p["url"]); print("-" * 60); print(p["prompt"]); sys.exit(0)
if args and args[0] == "--own":
    hits = [(i, p) for i, p in enumerate(prompts) if p["own"]]
else:
    kws = [a.lower() for a in args]
    hits = [(i, p) for i, p in enumerate(prompts)
            if all(k in (p["title"] + p["source"] + p["prompt"][:400]).lower() for k in kws)]
for i, p in hits[:50]:
    print(f"[{i}] {p['title']}  ({p['source']})")
print(f"-- {len(hits)} 条")
