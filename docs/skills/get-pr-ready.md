# Get PR ready

Ask “get this PR ready” with a PR number or URL; otherwise use the current branch's PR. Requires authenticated `gh` access to the repository.

## Behavior

Confirm the repository and head branch, preserve local work, and inspect failed checks, reviews, and all inline threads, including replies and outdated comments. Paginate all collections.

Fetch the latest base from the base repository. Merge it when its tip is not an ancestor of the PR head, even without reported conflicts. Respect repository history policy and do not rewrite published history without authorization.

Verify feedback against current code. Fix CI blockers, violated PR requirements, and blocking regressions introduced or worsened by the PR. Cover sibling paths and state transitions that break the same contract. Report non-blocking feedback separately. Get user approval before widening scope for a redesign, new contract, or product tradeoff. Test at the affected entry points or enforcement boundaries, then batch cohesive commits with any base update in one push.

Before each push, compare outgoing commits against the latest remote PR head. Push only the base update and in-scope fixes. Stop and report a blocker if the push would include unrelated local work.

Reply only for verified fixes, substantive disagreements, or needed clarification. For fixes already on the PR or successfully pushed, include the change, commit link, and actual validation results. Skip adequate existing replies and refetch after uncertain submissions. Delivery failures remain blockers.

Recheck the latest base/head, checks, and feedback. Address actionable issues before waiting for required checks and already-triggered review automation, including advisory automation. Confirm a review was published for the exact revision; use its base/head marker when available rather than the movable GitHub review commit ID. Recheck new findings and unresolved blockers; carry forward settled decisions and unchanged coverage unless the diff or new evidence invalidates them.

Wait in the foreground. If a watch times out or disconnects, refresh its status and resume waiting in the same session while the check or review is still queued or running.

## Ready state and limits

The PR is ready only when its head includes the freshly fetched base tip, required checks pass, required reviews are approved, and no blocking feedback or required acceptance gap remains. Report human or external blockers rather than pushing or triggering a review just to get a different verdict. Disclose advisory gaps separately.

Continue until ready unless two attempts to fix the same contract fail or you reach an explicit user limit. If work remains at that point, report progress, blockers, findings and validation before asking how to proceed.

If you set a round limit, each fix or base-update push and its checks and review count as one round. Same-head retries are excluded. The count carries across base changes and resumed work.

Disagreements need evidence in the original thread. Accepted or deferred risks require an explicit user decision. Leave resolution to reviewers unless requested; never resolve an unfixed concern, self-approve, or dismiss reviews.

Merge only on explicit request after verifying readiness. Match the verified head, recheck if it moves, and report queued merges as queued. Never bypass protections or defer checks to auto-merge.

## Evidence

Static observation: `skills/get-pr-ready/SKILL.md`. The manifest specifies numeric root-comment IDs for REST replies and safe JSON construction with `jq`. No feedback replies, tests, merges, or pushes were executed for this baseline.
