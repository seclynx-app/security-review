# Cyber Security by SecLynx

Which alerts need action, and what evidence shows a fix worked? Review Cloudflare DDoS notifications and GitHub checks in one SecLynx project. Draft a weekly cybersecurity report or prepare an ISO 27001 incident evidence log with open questions for the incident owner.

## Try it in a minute

In the plugin, connect **CyberSecurity Protection** by SecLynx, choose the fictional storefront demo and ask this question.

> What should I fix first today? Show the evidence, what we might be missing, and how to verify the fix.

**Example from the fictional storefront**

| Observation | Decision | What to check next |
| --- | --- | --- |
| The checkout access check failed. | Investigate checkout first. A successful retest has not been recorded. | Match a passing check to the relevant revision and verify access on the deployed version. |
| Cloudflare delivered a test notification. | Keep it out of the incident count. | The delivery path worked for this test. Actual service availability is still unknown. |

Try a second question.

> Turn the checkout finding into a ticket with acceptance criteria. Keep it as a draft.

If you enabled private follow-ups, ask to save that finding. Review the item on SecLynx, confirm within five minutes, then ask what has changed since you saved it. Archiving later removes it from your active list and leaves the original alert unchanged.

## What can I learn from a DDoS alert?

Ask “How many Cloudflare DDoS notifications were tests, new alerts or updates this week?” SecLynx groups recorded observations by alert and separates delivery tests. An HTTP DDoS notification records what Cloudflare reported. It cannot establish how long the application was down. The plugin helps with monitoring and review. It cannot enable DDoS protection or change network rules.

**Example with fictional data** · One test, one receipt, two samples, one end notice for the same alert and an unrelated end notice yield six rows. The review identifies one alert with a recorded start, one test and one unlinked end. The number of distinct attacks remains unknown.

## What can I prepare for an ISO 27001 review?

For one event, ask “Build an ISO27001 evidence log. Which decisions and original records do we still need?” The draft separates dated observations from decisions that require a human record. These example questions support an internal discussion of ISO/IEC 27001:2022. Your organization determines which controls apply.

| Fictional evidence | Still needed |
| --- | --- |
| E1 · Cloudflare alert received at 09:12 UTC | Who assessed it, when and with what rationale? |
| E2 · End notice received at 09:20 UTC | Which service measurements support recovery? |
| No supporting decision record was supplied | Where is the original record kept, and who can verify its handling? |

This workflow cannot verify organization-wide compliance or issue a certificate. For broader control reviews, see [Security Review by SecLynx](https://github.com/seclynx-app/security-review/tree/main/plugins/security-review).

## Installation

If you received a ZIP, use a Claude client that supports plugin archives. After this version is published to the SecLynx GitHub marketplace, you can install it in Claude Code.

```text
/plugin install seclynx-cyber-security --marketplace seclynx-app/security-review
```

With the SecLynx marketplace already configured, use `/plugin install seclynx-cyber-security@seclynx`. In Claude clients that accept plugin archives, upload the plugin ZIP and enable its connector. Organization policies can limit installation. A previously configured custom connection may have a different name. Check the exact endpoint before granting access.

## Connect your project

1. Enable **Cyber Security by SecLynx** in a supported Claude client. The included remote connection points to [SecLynx Cyber](https://seclynx.com/mcp/cyber). If you already have that connection, check which projects it can access.
2. Sign in to SecLynx through GitHub. Start with a connected repository or choose the demo. Select only the projects you intend to share. Newly connected projects need explicit authorization. Demo mode uses fictional data exclusively.
3. Leave write access off for a read-only review. To save or archive personal items, allow private follow-ups during consent. You can review and revoke access at [CyberSecurity Protection access](https://seclynx.com/app/cyber).
4. To review Cloudflare notifications, link a reporting source in SecLynx. A GitHub check review works without it. If several projects are available, choose one when prompted.

The [setup guide](https://seclynx.com/connect/cyber) covers sign-in, the tool list, recovery and retention. For GitHub release reviews, Supabase settings and audit preparation, the separate [standard SecLynx connector](https://seclynx.com/connect) covers those workflows.

## Choose a workflow

Ask in your own words. The 20 skills below are bundled with the plugin. Each starts from a decision or a deliverable. A draft stays in your conversation.

| Workflow | Example request |
| --- | --- |
| Cyber security checkup | What should I fix first today, and what could we be missing? |
| Monitoring coverage and blind spots | Why did my security alerts go quiet? Check the reporting gaps. |
| Security changes over time | Show new issues and verified fixes since yesterday at 14:00 UTC. |
| Cloudflare notification delivery | Was that Cloudflare notification just a test? |
| Cloudflare DDoS monitoring | We received six notifications this week. Which are tests, updates or separate alerts? |
| Cloudflare DDoS impact assessment | Cloudflare reported a DDoS event. Did our customers see errors? |
| Recovery verification | Can I tell the team the site has recovered? |
| GitHub fix verification | A newer build is green. Is the original checkout failure actually verified? |
| On-call incident handoff | Hand this incident to the next on-call engineer in five lines. |
| Remediation ticket draft | Write a ticket for the first finding, with a way for QA to verify it. |
| ISO 27001 incident evidence | Prepare a dated log for the auditor and identify missing decisions and original records. |
| Incident report and review | Draft a postmortem from the available incident timeline. Which facts still need confirmation? |
| Plain-language incident update | Draft an update for our founder. Can we say any customers were affected? |
| Weekly cyber security report | Write this week’s security report. What was verified, and what still needs an owner? |
| Review saved fixes | Which of my saved findings have new evidence, and which still need a retest? |
| Save a private follow-up | Save the checkout check we just reviewed to my private follow-ups. |
| Archive one private follow-up | Archive only my saved checkout follow-up. Leave the underlying alert alone. |
| Confirmations and retry recovery | I clicked the save link five minutes ago. Did anything actually change? |
| Project selection and access | Why can’t I see my second repository or the save option? |
| Plan and monitoring limits | We have two repositories and need daily monitoring. Which plan fits without paying for extras? |

## How to read a result

**A green build is one piece of evidence.** A later check on a different revision cannot establish that the original issue was fixed. A verified result applies to the specific check and revision it covers.

**A DDoS end notice has a narrow meaning.** It records the end notification. To support recovery, compare service availability and errors after the event. A single responding sample cannot establish continuous uptime.

**No observations can mean missing coverage.** Review timestamps, partial windows and disconnected sources. Records in a time window may describe several stages of one incident. A test delivery is separate from an incident.

## Seven MCP tools

| Tool | Access | Result |
| --- | --- | --- |
| `get_cyber_brief` | Read | Up to three priorities, project choices or setup instructions |
| `get_cyber_alert` | Read | One alert, up to 12 timeline entries and the evidence needed to verify a fix |
| `get_cyber_changes` | Read | Up to 15 observations with actual coverage dates over 24 hours or seven days |
| `get_cyber_coverage` | Read | Source status, last observation when available and reporting gaps |
| `list_cyber_followups` | Read | Up to 20 visible personal items and their latest comparable evidence |
| `save_cyber_followup` | Optional write | A confirmation request to save a private baseline |
| `archive_cyber_followup` | Optional write | A confirmation request to remove one item from the personal active list |

Each write requires a specific user request and a separate, signed-in confirmation in SecLynx. Opening the confirmation page alone leaves the list unchanged. A request expires after five minutes. Reusing the same request ID for an identical retry returns the existing result. A throttled user should wait ten minutes before trying again.

The connector reads recorded observations. It cannot run a website scan, change GitHub code or firewall rules, block traffic, schedule monitoring, send notifications, buy a plan or certify compliance. Drafts for tickets and status updates require human review.

## Resources and suggested prompts

When a client supports MCP resources, the connection offers three references.

| Resource | Use |
| --- | --- |
| `seclynx://cyber/evidence-states` | Interpret review, verification and unknown states |
| `seclynx://cyber/alert-coverage` | Understand source gaps and delivery tests |
| `seclynx://cyber/private-followups` | Check personal list permissions and confirmation behavior |

The server also offers `cyber_today`, `cyber_timeline`, `cyber_followups` and, with optional access, `cyber_save`. Its three remote skills cover triage, timelines and private follow-ups. They travel with the connection. The plugin adds reusable workflows and reporting formats. Client support for these surfaces varies.

## When to compare plans

One repository with weekly monitoring fits Free. If you need daily checks or want to cover a second repository, [compare SecLynx plans](https://seclynx.com/pricing?utm_source=claude&utm_medium=plugin&utm_campaign=cyber_security). Choose based on the number of projects you actually monitor, evidence history and the people who need access.

| Standard plan | Repositories | Monitoring | Protection history in SecLynx |
| --- | --- | --- | --- |
| Free | 1 | Weekly | 7 days |
| Shield | 2 | Daily | 30 days |
| Pro | 8 | Daily | 90 days |
| Agency | 25 | Daily | 90 days |

These are standard plan limits as of December 30, 2026. The current pricing page governs. A longer site history does not extend the connector's 24-hour and seven-day queries or private baseline lifetime. Result sizes and the temporary rate limit are separate from repository allowances. An upgrade cannot fix a missing permission, a disconnected source, an expired confirmation or a Claude usage limit.

## Privacy and troubleshooting

- **No project appears.** Check the account, selected projects and membership. If you are using the demo, reconnect and select a real project. The list alone cannot identify your subscription.
- **Five tools appear.** This is expected with read-only access. To enable the other two, reconnect and opt in to private follow-ups.
- **A link expired.** Request a fresh confirmation for the current item. Confirm in the same signed-in account. Never share a private link.
- **A save looks uncertain.** Check the current list and any receipt before retrying. SecLynx limits new preparations to 12 per user and project in ten minutes.
- **A record disappeared.** Expiry, access changes and retention can remove evidence. Disappearance alone cannot prove resolution.

The plugin includes instructions and one remote server configuration. It runs no local executable and adds no background collector. It requests only the project, item and version references, time windows and request IDs needed for the task. Results can include project labels, evidence summaries and timestamps. SecLynx keeps private baselines and request receipts for up to seven days with scheduled cleanup. Removing a project or deleting the account removes associated follow-up records. Claude has its own conversation settings.

[Privacy](https://seclynx.com/privacy) · [Terms](https://seclynx.com/terms) · [Setup](https://seclynx.com/connect/cyber) · [Support](mailto:info@seclynx.com) · [License](LICENSE)

For support, share the approximate time in UTC and a redacted description. Keep credentials, private links and customer records out of support messages.
