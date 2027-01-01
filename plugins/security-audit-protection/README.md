# Security Audit & Ongoing Protection

Run a security audit with SecLynx and return for a weekly review. Identify overdue evidence, check a fix against its retest and see whether monitoring is still reporting for an approved website.

## First review

Install the plugin and sign in to [Security Audit](https://seclynx.com/connect/audit). Start free with “Show a fictional security audit” or “Of 80 access decisions we reviewed 20 and found two exceptions. How much remains?” The second example has 60 unreviewed items. The two exceptions represent 10% of the sample. The population exception rate remains unknown.

For website checks, authorize [Website Security](https://seclynx.com/connect/websites) separately. Choose the fictional demo or one verified site. Ask “Are alerts being delivered and is our latest monitoring sample current?” Setup-only connections have limited results.

## Weekly review

Ask “Which findings still need evidence, and has monitoring gone quiet?” Confirm the scope and reporting period. Keep a redacted copy of the prior report for comparison. A delivery test shows whether a notice arrived. It cannot establish blocking or continuous protection. Reviews run when requested. The plugin installs no background job. Existing monitoring continues according to the site's SecLynx settings and provider access.

## Included skills

- [security audit](skills/security-audit/SKILL.md) — Start a security audit and prioritize evidence requests for access, changes, vendors, recovery, training and incidents.
- [audit sampling](skills/audit-sampling/SKILL.md) — Measure security audit sampling coverage and exceptions without exposing individual records.
- [audit evidence refresh](skills/audit-evidence-refresh/SKILL.md) — Check whether audit evidence covers the right period and when it needs renewal.
- [vendor security review](skills/vendor-security-review/SKILL.md) — Request supplier security evidence and plan the next vendor review.
- [recovery audit](skills/recovery-audit/SKILL.md) — Compare restore drill evidence to recovery time and data loss objectives.
- [audit remediation](skills/audit-remediation/SKILL.md) — Check if a security finding is ready to close after remediation and retesting.
- [audit findings trend](skills/audit-findings-trend/SKILL.md) — Reconcile an audit backlog between two reporting dates and explain discrepancies.
- [security audit report](skills/security-audit-report/SKILL.md) — Draft a management security audit report with evidence gaps, owners and next review dates.
- [access review cadence](skills/access-review-cadence/SKILL.md) — Plan periodic access reviews around missing identity coverage, changes and overdue approvals.
- [control evidence map](skills/control-evidence-map/SKILL.md) — Prepare a scoped evidence map for ISO 27001, SOC 2 and NIST CSF readiness discussions.
- [audit history check](skills/audit-history-check/SKILL.md) — Check continuity of signed audit activity indexes and identify unrepresented periods.
- [ongoing protection](skills/ongoing-protection/SKILL.md) — Review ongoing website protection by separating proxy state, alerts, fresh monitoring and response readiness.
- [monitoring continuity](skills/monitoring-continuity/SKILL.md) — Explain silence in website alerts and identify monitoring gaps before the next review.
- [website control audit](skills/website-control-audit/SKILL.md) — Review page-level WAF, rate limiting and response evidence for a website security audit.
- [incident evidence review](skills/incident-evidence-review/SKILL.md) — Prepare a website incident evidence timeline and an internal audit handoff.
- [weekly protection review](skills/weekly-protection-review/SKILL.md) — Run a weekly security audit follow-up that joins monitoring freshness with outstanding corrective work.
- [protection retest](skills/protection-retest/SKILL.md) — Check whether ongoing protection was observed after a remediation and what is still unverified.

## Data and permissions

Two remote HTTPS MCP servers use separate OAuth grants. The audit planner sends selected aggregate counts, status labels and time limits to https://seclynx.com/mcp/audit. An eligible organization owner can select a scope to read redacted evidence or verify original signed activity indexes. Website requests go to https://seclynx.com/mcp/websites and can return the selected hostname, recorded protection state, monitoring times and event summaries. Do not provide credentials, unredacted logs or personal records. SecLynx records usage and maintains authorization and account records under its [privacy policy](https://seclynx.com/privacy).

The workflows use read access. Separately granted write permissions can expose internal audit follow-up tasks and controls for an already enrolled website response, including pause and resume. These require additional access and approval. No skill invokes them. Review or revoke [audit access](https://seclynx.com/app/audit-access) and [website access](https://seclynx.com/app/website-access) separately.

## Limits and help

The free planning tools need no repository, connected organization or scan credits. [Organization evidence](https://seclynx.com/business) depends on account eligibility. Website coverage depends on setup and provider capabilities. A cooldown cannot be removed by upgrading. [Plans](https://seclynx.com/pricing) · [Terms](https://seclynx.com/terms) · [Support](mailto:info@seclynx.com)

This is a readiness review. It does not issue certifications, perform penetration tests or guarantee prevention.
