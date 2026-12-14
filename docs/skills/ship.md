# Ship

Invoke `ship` to publish the current work and merge when ready. Install it alongside [Create PR](create-pr.md) and [Get PR ready](get-pr-ready.md).

## Ticket selection

The skill checks repository requirements before reusing a ticket from the session, branch, commits or PR. If the repository requires a Jira ticket, for example, a GitHub issue alone won't suffice. The skill searches the required tracker before creating a missing ticket. It skips creation when tickets are optional.

## Publication and merge

The skill opens or updates the matching PR and verifies that it includes the intended changes and any ticket link. It then runs [Get PR ready](get-pr-ready.md) with merge authorization. A queued merge is reported separately from a confirmed merge. If blocked, the agent reports what needs attention.
