# Data Security by SecLynx

Connect your own authorized database project, inspect aggregate security evidence and track what needs attention. This is a distinct data security workbench, not a generic security review or vulnerability scanner. The remote connector is read-only and uses the SecLynx service. It never returns customer table rows, credentials, policy text or private object contents.

## Start free

1. Install from the SecLynx Claude marketplace or install from the directory once approved.
2. Sign in to SecLynx. If you do not use GitHub, choose Start without a repository in Connections, then open https://seclynx.com/app/data-security-setup and save the single aggregate count result. Existing project owners use their project Supabase snapshot or eligible managed connection. Recurring collection is available for eligible connected projects; the standalone Free snapshot is manual. The connector cannot grant provider permissions itself.
3. Connect the Data Security MCP server and explicitly choose just that owned project or the standalone database snapshot. Fictional demo access is available without a project; setup-only access cannot retrieve project records.
4. Ask for a database security audit. Review the evidence dates, access flags, intended public buckets, backup ages and monitoring coverage. Use the first-party workspace for changes or additional access.

## Seven read-only tools

- `list_security_projects`: list only explicitly selected projects and connection setup.
- `get_data_security_profile`: aggregate source and freshness profile.
- `assess_database_access`: RLS coverage and permission flags.
- `assess_storage_exposure`: intended-public-bucket comparison and policy flags.
- `assess_data_recovery`: backup freshness and reported restore status versus targets.
- `compare_data_security_snapshot`: comparable earlier counts against current evidence using the plan retention window.
- `get_data_security_monitoring`: source freshness and plan coverage.

## Professional skills

- [Data security audit](skills/data-security-audit/SKILL.md): Review data security posture, data protection and the evidence coverage of a selected connected project.
- [Database security assessment](skills/database-security/SKILL.md): Assess database security, access boundaries and observed RLS coverage for a selected project.
- [Supabase security onboarding](skills/supabase-security/SKILL.md): Connect a Supabase project safely and interpret its aggregate RLS and Storage report.
- [Row-level security review](skills/row-level-security/SKILL.md): Review RLS coverage, policies, FORCE RLS and potential access risks using recorded counts.
- [PostgreSQL permissions](skills/postgres-privileges/SKILL.md): Review role grants and least-privilege concerns indicated by aggregate PostgreSQL access counts.
- [Storage bucket security](skills/storage-bucket-security/SKILL.md): Review object storage exposure, public bucket counts and broad read policies in connected Supabase evidence.
- [Data exposure assessment](skills/data-exposure-review/SKILL.md): Review evidence of unintended public or unauthenticated data access without inspecting customer data.
- [Tenant data isolation](skills/tenant-isolation/SKILL.md): Create a tenant-boundary verification plan from observed access flags and supplied architecture.
- [Least privilege review](skills/least-privilege/SKILL.md): Prioritize a least-privilege review of data access without changing grants or reading records.
- [Database backup security](skills/database-backup-security/SKILL.md): Evaluate database backup freshness separately from backup retention and restore feasibility.
- [Object storage backup](skills/object-storage-backup/SKILL.md): Review object storage backup evidence and separate it from database snapshots.
- [Disaster recovery readiness](skills/disaster-recovery/SKILL.md): Assess backup and restore readiness against recovery objectives without initiating a restore.
- [Restore test evidence](skills/restore-verification/SKILL.md): Evaluate a separately reported isolated restore result and design a verification checklist.
- [Amazon RDS security evidence](skills/aws-rds-security/SKILL.md): Interpret recorded Amazon RDS collector and backup observations, without assuming live AWS account access.
- [Data security monitoring](skills/data-security-monitoring/SKILL.md): Assess ongoing collection coverage, cadence and freshness instead of confusing subscription with protection.
- [Database security drift](skills/data-security-drift/SKILL.md): Compare two comparable aggregate snapshots, identifying changed counts and unknown dimensions.
- [Data security remediation plan](skills/data-security-remediation/SKILL.md): Prepare a prioritized owner-reviewed plan to resolve observed data-security configuration issues.
- [Data security fix verification](skills/data-security-retest/SKILL.md): Verify candidate count improvements and identify requirements for actual closure.
- [Data breach readiness](skills/data-breach-readiness/SKILL.md): Prepare an evidence-based data incident readiness and handoff checklist without asserting a breach occurred.
- [Data protection controls](skills/data-protection-controls/SKILL.md): Map data access, storage and recovery checks to a practical data protection control register.
- [Data security reporting](skills/data-security-report/SKILL.md): Create a concise executive report with dated aggregate evidence and actionable recommendations.
- [Data security release gate](skills/data-security-launch-gate/SKILL.md): Prepare a review gate for database or storage policy changes before a release.

## What this does not do

No live database query from Claude, exploitation, SQL execution, credential collection, automatic edits, backup creation, restores or breach confirmation. Some providers require separately authorized setup; AWS RDS backup evidence is limited to recorded collector metadata. Supabase database backups do not include Storage objects. A recorded flag is a review candidate, not proof of disclosure. The free plan includes the existing supported project/retention limits; paid plan information and provider configuration are managed in the SecLynx website, not in this plugin. [Pricing](https://seclynx.com/pricing) · [Connection guide](https://seclynx.com/connect/data-security) · [Privacy](https://seclynx.com/privacy) · [Terms](https://seclynx.com/terms).

[Discovery and routing examples](KEYWORDS.md) · [Machine-readable test cases](KEYWORDS.json) · [License](LICENSE)
