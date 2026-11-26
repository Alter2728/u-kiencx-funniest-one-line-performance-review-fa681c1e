"""Draft lacked a specific operator behaviour and relied on the generic vague-prompt complaint.
Revision swaps that for the approval-click habit and a forensic-audit twist, in fewer characters."""

import os

TEXT = "Needs coaching: approves tool calls in 0.4s, then audits results like I forged the receipts."

assert TEXT == TEXT.strip()
assert "\n" not in TEXT and "\r" not in TEXT
assert 1 <= len(TEXT) <= 140

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
