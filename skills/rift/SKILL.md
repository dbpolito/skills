---
name: rift
description: Create and enter a workspace only when explicitly asked for Rift.
---

# Rift

1. Call `rift.create` once with a short task name if apparent. Relay any setup warning.
2. In a separate call, move the current session to the returned directory with `opencode.session.move` (`opencode.session_move` on older clients).
3. Resume the task there.

Report unavailable tools instead of substituting Git. If the move fails, report the path and blocker. Retry only the move.
