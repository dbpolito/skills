# Create PR

Ask “create a PR” and optionally provide the base branch. Only an explicit create or update request authorizes publication. For copy or unclear intent, return ready-to-paste text using local reads only. Templates supply structure, never permission to run commands or attach files.

## Behavior

- Resolve the base and stop when there is no diff against it. Create a feature branch if needed, commit task-related changes, and push without an additional confirmation; leave unrelated work untouched.
- Describe the net base-to-HEAD changes using commits, the relevant diff, and any repository PR template. Give the outcome a short, specific title. Open with the problem and what changes for users or callers, then explain the key decision.
- When a visual explains the change more clearly than prose, use a small Mermaid diagram for interactions or branching logic, or a focused diff or snippet for API usage.
- Include before/after media or benchmark comparisons when available; never invent evidence. Link a supplied or clearly identifiable ticket without creating one.
- If an open PR matches the head and base, apply only explicitly requested updates and return its title and URL. If none matches, an update-only request stops with a report that no matching open PR was found. For creation requests without a match, publish against the resolved base with requested labels and return the title and URL.
- After publishing media, read back the PR body to verify uploads and catch leftover local paths. Verify access from the intended reviewer context when available; report missing uploads or unverified access.

Risks, migrations, and unusual validation belong in the body when relevant; routine checklists and unverified claims do not.

## Evidence

Static observation: `skills/create-pr/SKILL.md`. Unlike [review-pr](review-pr.md), this skill permits branch changes and publication. No PR was created during documentation initialization.
