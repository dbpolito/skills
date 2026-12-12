# GitHub evidence

Scope the read token to evidence requests. Keep the normal `GH_TOKEN` for publication.

```sh
GH_TOKEN="${REVIEW_READ_TOKEN:-${GH_TOKEN:-}}" gh api "repos/$repo/issues/$issue" --jq .body
```

For private screenshots, fetch raw and rendered descriptions together:

```sh
snapshot=$(mktemp)
GH_TOKEN="${REVIEW_READ_TOKEN:-${GH_TOKEN:-}}" gh api "repos/$repo/pulls/$pr" \
  -H 'Accept: application/vnd.github.full+json' > "$snapshot"
```

For issue images use the issue endpoint instead. If the raw description changed since pinning, reassess it with its evidence.

Match Markdown images in `.body` to `.body_html` `<img src>` by alt text and order. Decode HTML entities and use only signed `https://private-user-images.githubusercontent.com/…` URLs. Keep them out of logs and reviews. Download needed images to temporary files with `curl --fail --silent --output "$image" "$url"` without auth headers. Open for comparison, then remove images and snapshot.
