# Review

Ask for a read-only review of uncommitted work (default), a branch against a base, a commit, or a PR. The reviewer returns findings without editing files, executing tests, or publishing. [Review loop](review-loop.md) and [Review PR](review-pr.md) supply their own comparisons and handle fixes or publication.

## Investigation

Branch reviews compare the requested candidate with its merge base against the specified or default base branch, regardless of the checkout. Merge commits are reviewed against their first parent unless another parent is requested.

A full pass assesses the selected diff independently before reading earlier findings. Follow-ups inspect the delta and active findings, carrying forward unchanged coverage and explicit decisions. Without a reliable baseline, start a full pass.

Trace observable behavior, check sibling paths and distinct state transitions sharing the failed assumption, and look for evidence disproving each candidate. Report verified variants together. Give each root cause a severity, blocking disposition, location, trigger, impact, and required behavior. Separate optional improvements.

## Verdict

| Active findings | Grade |
| --- | --- |
| None | ★★★★★ |
| Medium only: meaningful edge cases | ★★★★☆ |
| One high: normal-use regression or broken supported contract | ★★★☆☆ |
| Multiple high | ★★☆☆☆ |
| Any critical: security exposure, data loss, broken deployment, severe customer impact | ★☆☆☆☆ |

Critical and high findings block. Medium findings still count toward the grade, but can be non-blocking when impact is bounded, the workflow remains usable, and acceptance, security and data integrity guarantees hold. Consider combined impact.

Disclose accepted or deferred risks without lowering the grade. Missing evidence that blocks assessment of material behavior or an explicit acceptance criterion means **Review incomplete**. Grade code separately only if its coverage is complete. Five stars does not establish that tests or CI passed.

## Evidence

Static observation: `skills/review/SKILL.md`. Runtime grading has not been verified.
