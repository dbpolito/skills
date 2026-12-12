---
name: worktree
description: Create and enter an isolated checkout using the project's worktree strategy. Explicit Rift requests use the rift skill.
---

# Worktree

1. Call `opencode.worktree_create` once. Choose a short task-based `name` using lowercase letters, digits, and internal hyphens. Allow for generated prefixes and suffixes within the 63-character DNS label limit.
2. In a separate call, move the current session to the returned directory with `opencode.session.move` (`opencode.session_move` on older clients).
3. Resume the task there.

Report unavailable tools. If the move fails, report the path and blocker. Retry only the move to that path.
