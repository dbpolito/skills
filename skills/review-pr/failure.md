# Review automation failure

Log the reason. For an open, non-draft PR still at both pinned SHAs, post one top-level **Review automation failure** comment explaining the automation failure and linking the CI run. Closed, draft, or superseded PRs need only a log message.

Include `<!-- review-pr-failure:RUN_ID:BASE_SHA:HEAD_SHA -->` with actual values, excluding run attempt. Search all comment pages for this account's matching marker before posting and after uncertain submissions. Reuse a match. Recheck freshness immediately before posting.

If freshness, history, or delivery cannot be confirmed, log why delivery couldn't be confirmed. Never retry blindly.
