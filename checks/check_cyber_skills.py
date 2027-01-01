"""Run with python3 checks/check_cyber_skills.py before releasing Cyber Security."""
import json
import re
from pathlib import Path

plugin = Path(__file__).resolve().parents[1] / "plugins" / "cyber-security"
servers = json.loads((plugin / ".mcp.json").read_text())["mcpServers"]
if servers["seclynx-cyber"]["url"] != "https://seclynx.com/mcp/cyber":
    raise SystemExit("Review the trusted confirmation origin before changing MCP configuration")
skills = list((plugin / "skills").rglob("SKILL.md"))
if len(skills) < 20:
    raise SystemExit("Missing cyber skills")
for skill in skills:
    body = skill.read_text(encoding="utf-8")
    if re.search(r"[a-z][a-z0-9+.-]*://|\bevent\.(?:at|kind)\b|www\.|seclynx\.com|\]\(|^`{3}|^~~~", body, re.I | re.M):
        raise SystemExit(f"{skill}: keep web addresses and code blocks out of instructions")
    if "Never construct" in body and not all(term in body for term in (
        "exact same HTTPS origin", "/app/cyber/confirm/", "withhold the link",
        "Never construct, open or approve", "no query or fragment"
    )):
        raise SystemExit(f"{skill}: check confirmation safeguards")
print(f"Checked {len(skills)} cyber skills")
