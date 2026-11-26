---
name: get-pr-ready
description: Fix CI failures and address review feedback on an existing PR. Use when asked to get a PR ready for merge.
---

# Get PR ready

Use the given PR or the current branch's PR. Follow repository instructions and preserve local work.

Run synchronously in this session: wait for `gh` watches in the foreground. If a watch times out or disconnects, refresh its status and resume watching while the check or review is queued or running. End the wait when it finishes, the PR revision changes, or a concrete blocker prevents further progress, such as required human action or a tool failure that persists after retrying. Report the specific blocker and what remains pending. Don’t switch to async or schedule a recheck.

1. Confirm the repository and PR's head branch. Use `gh` to inspect failed checks, reviews, and inline review threads, including replies and outdated threads. Paginate every collection, including comments within threads.
2. Fetch the PR's base branch from the base repository. If its latest tip is not an ancestor of the PR head, merge it into the PR branch and resolve conflicts, even if GitHub reports no conflicts. Follow repository history policy; do not rewrite published history without authorization.
3. Verify feedback against current code and group issues by root cause. Fix only CI blockers, unmet PR requirements, and material regressions the PR introduced or worsened. Include sibling paths only if they share the root cause and violate the same requirement or contract. Explain options and get approval before widening scope for a redesign, new contract, or product tradeoff. Test at the affected entry point or enforcement boundary, review the diff for regressions, then commit and push cohesive fixes without including unrelated local work.
4. Reply in the original threads for fixes you pushed or verified on the PR, unless an adequate reply already exists. Include outdated threads even if a newer review approves. Follow the reply rules below.
5. Check the current base, head, checks, and feedback even if no push was needed. Address actionable issues before waiting.
   - Watch required checks with `gh pr checks <number> --repo <owner/repo> --required --watch --fail-fast`.
   - Wait for already-triggered review automation for the current head, even when advisory. For GitHub Actions, identify the run for that head and watch it with `gh run watch <run-id> --repo <owner/repo> --exit-status`.
   - Read the published review and its threads. Match revision-aware reviews by their base/head marker, not GitHub's movable review commit ID; for other automation, verify the reviewed head from its publication or run. A successful run alone is not a review verdict. Recheck new findings and unresolved blockers against current code; carry forward settled decisions and unchanged coverage unless the diff or new evidence invalidates them.
6. Re-fetch the base and verify the PR head after waiting. Repeat if either moved or there is a concrete fix to make; do not push or retrigger review just to seek a different verdict. Report readiness only if the current head includes the fresh base tip, required checks and reviews pass for that revision, and no actionable feedback or required acceptance gap remains. Report blockers, including missing or incomplete required checks or reviews and failed replies. Report advisory gaps separately unless they block an explicit acceptance criterion.

## Reply to review feedback

- Reply in the original inline thread, not only in a top-level PR summary. For a fix, briefly state what changed, link the pushed commit, and report relevant validation accurately. Never claim a fix is pushed before the push succeeds or claim unrun tests passed.
- For a disagreement, explain the code evidence in that thread; ask there when clarification is needed. Record accepted or deferred risks only with an explicit user decision, and link that decision. Unresolved thread status alone does not mean a defect remains, and outdated status or approval alone does not prove a fix.
- Use the root review comment's numeric ID with `gh api --method POST repos/OWNER/REPO/pulls/NUMBER/comments/COMMENT_ID/replies`. Build the JSON body with `jq` and pass it through `--input -` to preserve Markdown safely. GraphQL thread IDs are not REST comment IDs.
- Read existing replies before posting. Avoid duplicate responses for the same fix or decision. Confirm the API response; after an uncertain submission, refetch the thread before retrying. If replying fails, report it as a blocker rather than silently considering feedback handled.
- Leave thread resolution to reviewers unless the user explicitly asks you to resolve addressed threads. Never resolve an unfixed concern to make the PR appear ready.

## Merge only on request

Never self-approve or dismiss reviews. Merge only if the user explicitly asks (including “merge when ready”) and step 6 passes. Use `gh pr merge <number> --repo <owner/repo> --match-head-commit <verified-head-sha>` with the repository's merge policy. Recheck readiness if the head changes. Do not use `--auto` to defer checks or `--admin` to bypass protections. If GitHub queues the merge, report it as queued, not merged.
