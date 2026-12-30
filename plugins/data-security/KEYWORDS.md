# Data Security discovery and routing QA

Primary intent: find a product to connect and review data security, not a generic definition. Exact keywords in the manifest are grounded in supported workflows; additional example searches are evaluation cases, not hidden ranking text. Do not claim rankings or search volumes without actual marketplace data.

| Skill | Example user search | Expected evidence |
|---|---|---|
| Data security audit | Data security assessment, data protection audit, data security posture | A one-page evidence register with observation source/time, scope, review flags, backup gaps, owner action and verification condition. |
| Database security assessment | database security, database security audit, database protection | Coverage, count categories, freshness, known limitations and the top three verification tasks. |
| Supabase security onboarding | Supabase security, Supabase security audit, Supabase database security | Selected project, connection mode, count freshness, next step to complete connection. If setup is incomplete, state exactly what is missing. |
| Row-level security review | row level security, RLS audit, Postgres RLS | RLS coverage table with separate flags, intended access assumptions, and negative/positive test checklist. |
| PostgreSQL permissions | PostgreSQL security, database permissions, database access control | Role-specific review matrix of signals, unknowns, and owner checks; no broad revoke instructions. |
| Storage bucket security | storage security, storage bucket security, Supabase storage security | Observed and intended public counts, overage, wide-read indicators, and safe verification checklist. |
| Data exposure assessment | data exposure, data leakage risk, data breach prevention | Exposure hypotheses with severity rationale, evidence confidence, owner verification and incident escalation criteria. |
| Tenant data isolation | tenant isolation, multi tenant security, cross tenant data access | Synthetic tenant access matrix with expected outcomes, findings and exact retest evidence needed. |
| Least privilege review | least privilege, access privilege review, data access governance | A before/after intended-access matrix, candidate review actions and regression checks. |
| Database backup security | database backup security, database backups, backup monitoring | Per-source latest backup, age, objective and observed/unknown status, plus missing retention evidence. |
| Object storage backup | object storage backup, storage backup security, file backup protection | Storage backup age and target, independent coverage unknowns, proposed isolated recovery evidence. |
| Disaster recovery readiness | disaster recovery, data recovery readiness, RPO RTO | Objective-versus-evidence matrix, unknown RTO, and a prioritized rehearsal plan. |
| Restore test evidence | restore testing, backup restore verification, recovery testing | Restore evidence age, reported outcome, verification gaps and rehearsal checklist with explicit success conditions. |
| Amazon RDS security evidence | AWS database security, Amazon RDS security, RDS backup monitoring | RDS evidence source, timestamp, freshness and actionable gaps; label metadata limits. |
| Data security monitoring | data security monitoring, continuous database monitoring, database security alerts | Monitoring health table with source, latest run, permitted retention and action to reconnect or verify. |
| Database security drift | data security drift, database configuration drift, permission drift | Before/after timestamps, comparable fields and count deltas, missing fields and verification steps. |
| Data security remediation plan | data security remediation, database security hardening, data protection recommendations | Prioritized remediation queue, impact and regression tests, owner decision and closure criteria. |
| Data security fix verification | database security retest, security remediation verification, data protection verification | Before/after delta, remaining review flags, test evidence status, and 'candidate' or 'unverified' closure. |
| Data breach readiness | data breach readiness, data breach response, data incident preparedness | Incident readiness brief, confidence, evidence gaps, decision owners and urgent next review actions. |
| Data protection controls | data protection, data safeguards, data security controls | Control register with evidence, scope, gap, owner and review date. No certification. |
| Data security reporting | data security report, database security report, data security risk report | Executive summary, evidence table, top three risks, next owner checks and monitoring status. |
| Data security release gate | database release security, data security release review, RLS change review | Release decision support: evidence fresh/unknown, risk candidates, required tests, and owner approval checklist. |
