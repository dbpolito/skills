---
name: create-pr
description: Open a GitHub PR or draft its title and body.
---

# Create PR

**Copy only:** Use the writing guidelines below and return ready-to-paste text. Leave Git and GitHub unchanged.

## Publish

1. Resolve and fetch the base. Check for an open PR for this head and base.
   - If one exists, apply any explicitly requested updates with `gh pr edit`, then go to step 4.
   - If none exists and the request is update-only, report that no matching open PR was found and stop.
2. Create a feature branch if needed. Commit only task changes, preserve unrelated work, and merge the base if behind. Stop if the resulting diff is empty.
3. Write the PR, push the branch, and run `gh pr create` against the resolved base with requested labels. No extra confirmation needed.
4. Return the URL and title. For attachments, read back the body even after partial upload failure. Check each upload, leftover local paths, and access as the intended reviewer when possible. Report missing media or unverified access.

## Write

Read the template, commits, and net base-to-HEAD diff. Follow the template. Give the outcome a short, specific title. Explain purpose and reviewer-relevant changes with concise bullets, snippets, or Mermaid where useful. Skip commit chronology, file lists, routine test reports, and filler.

Link only supplied or clearly identifiable tickets; never create one. Mention relevant risks, migrations, and unusual validation. Use tables for available before/after media or baseline/candidate measurements. When publishing, repeat `--attach PATH` per local image or video and reference it inline, e.g. `![After](./after.png)`.
