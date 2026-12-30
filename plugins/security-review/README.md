# Security Review by SecLynx

Which security issue needs attention first? SecLynx uses existing GitHub, Cloudflare and Supabase records to show what failed, what changed and which checks are missing. Ask for a security review of one app, a cyber risk brief for a founder or a monthly cybersecurity report for your team.

A green build can belong to a different revision. Before a release, ask Claude to match the recorded result to the commit you plan to ship. If the evidence covers an older build, the review flags the gap.

## Start with one project

1. Connect your repository to [SecLynx](https://seclynx.com/setup). Cloud reports need the corresponding provider connection.
2. Enable the plugin and sign in to [SecLynx through OAuth](https://seclynx.com/connect). Review access before allowing it. Read access covers current and future projects you can access. Naming a project in chat narrows the answer. The grant still covers all accessible projects.
3. Ask “Which security issue should we fix first in my project?” Include the repository name if you have more than one. Compare the reported check and timestamp with your workspace.

## Nine ways to use the plugin

| Ask Claude | What you get |
| --- | --- |
| What should I fix first in my app’s security? | A short ranked action list with evidence and a way to verify each fix. |
| What cyber risk deserves our attention this week? | A decision brief connecting a technical observation to a possible business consequence. |
| Do the checks cover the revision I want to deploy? | A release recommendation tied to the exact revision. |
| Which recorded checks still matter for this pull request? | A comparison of the current PR head, check results and review decisions. |
| Which dependency updates should we review first? | A prioritized package queue with patch availability and coverage limits. |
| Did the Cloudflare alert coincide with service errors? | A timeline separating traffic, notification delivery and service impact. |
| What does our Supabase report actually cover? | A coverage summary for database and storage settings. |
| Which ISO 27001 reviews are overdue? | An evidence register highlighting gaps and review dates. |
| Prepare a monthly cybersecurity report. Is the period complete? | A shareable status report with the reporting window and next actions. |

## Example release review

Suppose you ask about revision B, but the only passing result is for revision A.

> **Incomplete evidence.** The recorded check passed for A. No result covers B in the available history. Verify the required checks on B before deciding to deploy.

## If records are missing

If Claude cannot find the project, check the repository owner and name, then confirm that the same project is visible in SecLynx. For an empty cloud report, check the provider connection and last sync date. If access has expired, reconnect with read access in [Connections](https://seclynx.com/connect).

## Access and limits

The skills request read operations through the SecLynx MCP server at https://seclynx.com/mcp. Depending on the question, they send project identifiers, a revision or a finding ID. They retrieve relevant project metadata, recorded checks, cloud observations, alerts, control evidence or reports. Results enter the Claude conversation. Treat them as private project information.

The plugin has no scripts, hooks, local storage, background scheduler or additional service destinations. It does not scan targets, change settings, deploy code, approve patches or send reports. Coverage depends on connected sources and recent syncs. A missing observation cannot prove that a project is safe or compliant.

For a practice run, provide a fictional example and ask for an offline review. The skills can analyze supplied evidence without connecting. Revoke assistant access in SecLynx Connections.

[Admin guide](https://seclynx.com/connect/claude-admin) · [Privacy](https://seclynx.com/privacy) · [Support](mailto:info@seclynx.com) · [Service terms](https://seclynx.com/terms) · [Plugin license](LICENSE)
