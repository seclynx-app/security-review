# SecLynx search and task coverage

The [plugin manifest](plugins/security-review/.claude-plugin/plugin.json) contains 40 terms. An additional 52 phrases in [KEYWORDS.json](KEYWORDS.json) are examples for testing how people describe the same tasks. The counts describe this test set. Search volume and directory placement have not been measured.

## Test the installed skills

Start a fresh chat for each example. For a live review, name a connected project you can access. Record which skill loaded, whether the read succeeded and whether the answer respected the evidence limit. A useful answer without a visible skill selection does not establish automatic activation.

| Skill | Example | What to check |
| --- | --- | --- |
| [security-review](plugins/security-review/skills/security-review/SKILL.md) | What should I fix first in my app’s security? | Rank recorded failures and name the evidence needed to close each one. |
| [cyber-risk](plugins/security-review/skills/cyber-risk/SKILL.md) | What cyber risk deserves the founder’s attention this week? | Distinguish measured failures from possible business impact. |
| [security-report](plugins/security-review/skills/security-report/SKILL.md) | Prepare a monthly cybersecurity report. Is the period complete? | State the reporting window and avoid comparing incomplete periods. |
| [release-security](plugins/security-review/skills/release-security/SKILL.md) | Do the security checks cover the exact revision I want to deploy? | Match the result to the requested revision and separate deployment evidence. |
| [pull-request-review](plugins/security-review/skills/pull-request-review/SKILL.md) | Does the approval cover the latest commit on this pull request? | Match approvals to the current head commit. |
| [dependency-triage](plugins/security-review/skills/dependency-triage/SKILL.md) | Which open Dependabot alerts have an available patch? | Use reported versions and flag any missing installation evidence. |
| [cloud-security](plugins/security-review/skills/cloud-security/SKILL.md) | Did the Cloudflare alert coincide with service errors? | Separate notification delivery, traffic observations and impact. |
| [supabase-security](plugins/security-review/skills/supabase-security/SKILL.md) | What does the Supabase report tell us about row level security coverage? | State the denominator when available and distinguish settings from tested policies. |
| [audit-readiness](plugins/security-review/skills/audit-readiness/SKILL.md) | Which ISO 27001 controls need fresh evidence? | Identify evidence gaps and review dates without asserting certification. |

## Terms in the manifest

| Task | Search terms |
| --- | --- |
| security-review | security, security review, application security, website security, security posture, security findings, SecLynx |
| cyber-risk | cyber, cybersecurity, cyber security, cyber risk, cyber risk assessment, cybersecurity risk |
| security-report | cybersecurity report, security report, weekly security report, monthly security report |
| release-security | release security, deployment security, release readiness, CI/CD security |
| pull-request-review | GitHub security, pull request security, PR review, GitHub Actions |
| dependency-triage | dependency security, Dependabot, vulnerability management, patch prioritization |
| cloud-security | cloud security, Cloudflare, DDoS monitoring, Cloudflare alerts |
| supabase-security | Supabase security, database security, row level security |
| audit-readiness | security audit, ISO 27001, audit readiness, compliance evidence |

## Check directory visibility after listing

Check security, cyber, cybersecurity and cyber security separately. Record the date, language, filters and visible position of the exact listing, including a missing result. Compare like sessions and change one listing field at a time. Keep directory visibility, skill activation and successful project reads as separate measurements.
