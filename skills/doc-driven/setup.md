# Initialize product docs

Document existing behavior only. Preserve unrelated docs and reconcile drafts against evidence.

1. Establish purpose, users, and main flows from manifests, entry points, user-facing surfaces, implementation, and tests. Trace a representative flow. For skills, read manifests and supporting references. Ask if purpose is unclear.
2. Summarize the product and announce the smallest useful structure before writing. Default to `docs/index.md` plus one representative area, respecting narrower requests. For small skill collections, use `docs/skills/<name>.md` per skill covering usage, behavior, and limits.
3. Link covered areas from the overview and state coverage limits. For apps, keep layout, interactions, states, and unique behavior in `pages/<surface>.md`. Extract reused functionality into `features/<behavior>.md` and shared permissions, validation, or formatting into `rules/<rule>.md` only as needed.
4. Distinguish static observations, test expectations, and user-confirmed intent. Cite sources outside docs with code-formatted paths or repository URLs. Record uncertainty and suspected bugs as open questions. Include clarifying acceptance examples with execution status. Avoid inferred states, measurements, or rules.

## Viewer

Preserve existing preferences. Use ordinary Markdown, relative `.md` links, and Mermaid fences where useful. For a new viewer, adapt `docs/docmd.config.json`:

```json
{
  "title": "Project name",
  "src": ".",
  "out": "./.docmd-site",
  "plugins": { "ai": false, "search": true, "mermaid": true },
  "navigation": [{ "title": "Overview", "path": "/" }]
}
```

Keep navigation in sync, Overview first. Give groups `title`, `children`, and `collapsible: false` for always-visible links. Ignore `/node_modules/` and `/.docmd-site/` in `docs/.gitignore` and exclude both from source scanning.

Work **inside `docs/`**. An installed `docmd` can still fetch missing plugins. Before any viewer command, review the configuration and verify that the trusted CLI, enabled plugins, and runtime dependencies are installed locally and automatic installs are disabled or blocked by the environment. If any prerequisite is unverified, skip steps 1–2, report the gap, and finish static checks in step 3.

1. With the installed CLI, run `docmd build`, `docmd validate`, then rebuild to detect rescanning. Check installed schema and plugin warnings even on success. Report dependency conflicts. For new viewers, check generated HTML for unwanted AI widget or client assets.
2. When practical, smoke-test the dev server in the foreground under user control. With browser authorization, check title, visible groups, a real search result, and a Mermaid flowchart in a disposable fixture.
3. Document the prerequisites alongside `(cd docs && docmd dev)` in the overview, README, and response, adapting the executable path as needed. Check links, coverage limits, uncertainty, and ignored output. The diff should contain only docs and viewer setup. Report checks, gaps, and untested behavior including live reload. **Stop for review.**
