# Security Review by SecLynx

A passing build can belong to a different revision from the one you plan to ship. Ask Claude to compare the two using SecLynx records. You get the revision checked, the evidence still missing and the next decision for your team.

Use the plugin for an application security review, a cyber risk brief or a recurring cybersecurity report. It works with existing observations from your connected projects.

## Start with one project

1. Connect your repository to [SecLynx](https://seclynx.com/setup). Cloud reports need the corresponding provider connection.
2. Enable the plugin and sign in to [SecLynx through OAuth](https://seclynx.com/connect). Review access before allowing it. Read access covers current and future projects you can access. A project name in chat limits the answer, not the grant.
3. Ask “Which security issue should we fix first in my project?” Include the repository name if you have more than one. Compare the reported check and timestamp with your workspace.

## Nine ways to use the plugin

| Ask Claude | What you get |
| --- | --- |
| What should I fix first in my app? | A short ranked action list with evidence and a way to verify each fix. |
| What cyber risk deserves our attention this week? | A decision brief connecting a technical observation to a possible business consequence. |
| Do the checks cover the revision I want to deploy? | A release recommendation tied to the exact revision. |
| Which recorded checks still matter for this pull request? | A comparison of the current PR head, check results and review decisions. |
| Which dependency updates should we review first? | A prioritized package queue with patch availability and coverage limits. |
| Did the Cloudflare alert coincide with service errors? | A timeline separating traffic, notification delivery and service impact. |
| What does our Supabase report actually cover? | A coverage summary for database and storage settings. |
| Which ISO 27001 reviews are overdue? | An evidence register highlighting gaps and review dates. |
| Summarize this month’s cybersecurity activity for the team. | A shareable status report with the reporting window and next actions. |

## Example release review

Suppose you ask about revision B, but the only passing result is for revision A.

> **Incomplete evidence.** The recorded check passed for A. No result covers B in the available history. Verify the required checks on B before deciding to deploy.

## Access and limits

The skills request read operations through the SecLynx MCP server at https://seclynx.com/mcp. Depending on the question, they send project identifiers, a revision or a finding ID. They retrieve relevant project metadata, recorded checks, cloud observations, alerts, control evidence or reports. Results enter the Claude conversation. Treat them as private project information.

The plugin has no scripts, hooks, local storage, background scheduler or additional service destinations. It does not scan targets, change settings, deploy code, approve patches or send reports. Coverage depends on connected sources and recent syncs. A missing observation cannot prove that a project is safe or compliant.

For a practice run, provide a fictional example and ask for an offline review. The skills can analyze supplied evidence without connecting. Revoke assistant access in SecLynx Connections.

[Admin guide](https://seclynx.com/connect/claude-admin) · [Privacy](https://seclynx.com/privacy) · [Support](mailto:info@seclynx.com) · [Plugin license](LICENSE)
