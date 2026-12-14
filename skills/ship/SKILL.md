---
name: ship
description: Ship the current work through a GitHub PR when the user says “ship” or “ship it” about branch changes, or asks to open a PR and merge when ready, including any required ticket.
---

# Ship

An explicit `ship` invocation or “ship it” for the current branch requests publication and merge when ready. Otherwise require the user to request both. Honor narrower instructions. Confirm `create-pr` and `get-pr-ready` are available before publishing anything.

1. **Identify the work.** Check the session, local changes, branch commits, intended base and matching PR. On resume, verify the PR's repository, head and base. If the work is already merged or there's nothing to ship, report that and stop.
2. **Resolve the ticket.** Check repository instructions, contribution rules and PR requirements for this change. Look for relevant issues or tickets in the session, branch, commits and existing PR.
   - Reuse a ticket that covers this work and satisfies the repository's requirements. If tickets are optional, reuse a relevant reference or proceed without one.
   - For any unmet ticket requirement, search the designated tracker first. Reuse a match. If none exists, use the repository's ticket workflow and template to describe the problem and expected outcome. Capture the returned ID and URL. If the target is ambiguous or a required lookup fails, stop before creating a duplicate.
3. **Publish.** Load `create-pr` in publish mode with the resolved ticket and base. Reuse a matching open PR, adding any missing ticket link per repository convention while preserving existing text. For an existing PR, commit and push any remaining task changes after checking the remote head and outgoing diff. Verify the PR includes the intended work and ticket reference before continuing.
4. **Merge when ready.** Load `get-pr-ready` for that exact PR with “merge when ready.” Follow its readiness loop, limits and verified-head merge rules. Report the ticket and PR links, then the confirmed merge, queue status or specific blocker.
