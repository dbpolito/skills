# GitHub evidence

Use the verified `repos/OWNER/REPO/issues/NUMBER` or `repos/OWNER/REPO/pulls/NUMBER` endpoint. Scope read access to evidence requests; keep publication credentials unchanged. Read only the raw description and timestamp:

```sh
GH_TOKEN="${REVIEW_READ_TOKEN:-${GH_TOKEN:-}}" gh api "$endpoint" --jq '{body,updated_at}'
```

For a needed private screenshot, use Python 3 and the [installed helper](scripts/screenshot.py) from the trusted skill directory, never a PR checkout copy. Select by position among private images, starting at 1:

```sh
python3 -I "$skill_dir/scripts/screenshot.py" "$endpoint" "$position"
```

Match the returned alt text and order to the Markdown. If the description changed since pinning or `updated_at` differs, reread and reassess before relying on the image. Inspect the temporary file as data, then delete it even on mismatch. On failure or ambiguity report the evidence gap. Keep rendered HTML, signed URLs, and tokens out of tool output, logs, and reviews.
