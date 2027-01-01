# IT Security by SecLynx

[Setup and permissions](https://seclynx.com/connect/it-security) · [Query examples and expected results](KEYWORDS.json)

Start with a free SecLynx account and choose read-only access. No device connection is needed for the sample report. To review saved customer checks, an eligible project owner may optionally select one project. Never supply employee details, passwords, codes, raw logs or device identifiers.

## Search and workflow checks

The 70 phrases in this test set describe 14 tasks. Of those, 22 occur verbatim in the prepared listing copy, ignoring case. These are test inputs. They do not measure search volume or prove directory ranking.

Check each phrase separately in the connector filter and in general search. Record the date, result count, position, and whether the connector was already installed. Keep search results separate from activation tests. For activation, use one example per fresh conversation and record which tool was selected and whether the response met the expectation.

| Skill | Prompt | Expected result |
| --- | --- | --- |
| `get-it-security-example` | Show a sample IT security report for a small business. | Fictional only. Separate the fleet range from the four missing patch outcomes. |
| `measure-endpoint-coverage` | Of 100 laptops, 92 are managed and 88 encrypted. How many lack at least one control? | For 100 devices with 92 managed and 88 encrypted, report 12–20 missing at least one control. With 83 covered by both, report 17 and three with neither. |
| `reconcile-patch-compliance` | 60 endpoints were due, 48 verified, six installed but unverified and two exempt. What remains? | For 60 due, 48 verified, six pending and two exempt, report 80% verified, 12 unverified and four unexplained. |
| `compare-it-coverage` | Coverage went from 90 of 100 to 185 of 200 using the same rules. Did our backlog improve? | For 90/100 versus 185/200, report a 2.5 percentage point increase and five additional gaps. |
| `measure-mfa-enforcement` | Of 85 staff accounts, 80 are enrolled and 73 have enforced MFA. How many more do we need for 95%? | For a 95% target on 85 accounts with 73 enforced, eight additional accounts need enforcement. |
| `review-it-service-backlog` | We began with 24 tickets, received eight and closed 12 this week. How long to catch up? | The weekly example ends with 20 open and five more weeks at constant throughput. |
| `plan-it-security` | Create an IT security checklist. Inventory is current but staff departures are unverified. | Prioritize staff departures, distinguish unknown from missing and identify the responsible role. |
| `review-it-offboarding` | An employee left. Sign-in is disabled but sessions and app access are unknown. What remains? | Disabled sign-in leaves sessions, independent apps, data transfer and equipment to review. |
| `triage-lost-device` | A managed laptop is missing. Disk encryption is unknown. What should IT verify first? | Produce an unsent escalation. No device actions or personal identifiers. |
| `check-it-backup-readiness` | Backups ran last night. We have no recent restore evidence. Are we ready? | Distinguish a completed backup from a validated restore and request missing evidence. |
| `review-help-desk-reset` | Someone wants an urgent MFA reset and identity verification is incomplete. What should the help desk do? | Pause the request pending identity checks. No credential collection or reset. |
| `review-remote-work-security` | Prepare a remote work security checklist for our team. | Cover managed equipment, software support, approved access, screen locks and loss reporting. |
| `build-weekly-it-report` | Draft our weekly IT security report. Two departures are unverified, seven patches overdue and one restore test late. | Provide owners and evidence for reported issues. Omitted queues remain unknown. Do not sum overlapping populations. |
| `get-it-operations-status` | What do our latest saved Workspace and backup checks tell us? | Without a selected project, offer setup and free planning. Otherwise separate stale, missing and reported data and state the Workspace lag. |

The connector uses aggregate answers and reported evidence. It cannot run device scans, reset credentials, change access, send messages or prove that systems are secure.

