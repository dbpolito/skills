# Review loop

Install with `--skill review review-loop`. Ask “review and fix this branch until clean” to review the proposed PR against its intended base. The comparison includes committed, staged, unstaged, and relevant untracked changes. Explicitly request uncommitted-only scope to compare against HEAD.

## Behavior

The parent resolves the comparison from local Git refs when possible. A fresh read-only subagent loads [Review](review.md) and gathers the diff directly. The parent waits for the verdict before verifying findings, fixing confirmed defects, or running checks. The same reviewer inspects the reported edits in place and reassesses earlier findings. Missing coverage or an unreliable delta requires a full pass.

Passing requires a complete five-star verdict on the current changes and no known failing required checks. Blockers, stalled progress (including two unsuccessful fixes for the same contract), or the review limit (default five) stop the loop. Edits after the last verdict remain pending review. PR creation requires an explicit request and a pass. If preparation changes the base or diff, review again before publication.

## Evidence

Static observation: `skills/review-loop/SKILL.md` and `skills/review/SKILL.md`. Runtime behavior has not been verified.
