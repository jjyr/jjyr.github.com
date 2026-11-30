# JJy Minimal Hugo Site

## Branch Strategy

- `archive`: frozen legacy Jekyll snapshot
- `source`: default branch, Hugo source only
- `master`: legacy generated static output snapshot

Do not merge `master` back into `source`.

## Local Development (source)

```bash
hugo server -D
```

## Build

```bash
hugo --minify
```

Generated files are written to `public/`.

## Deploy

Install Hugo, uv, agy, jpegtran (libjpeg-turbo) and hk 2.4.0. Log in to agy and select a model from `agy models`. Configure each clone once:

```bash
git config --local alias.publish '!uv run --script scripts/publish.py'
git config --local core.hooksPath .githooks
git config --local blog.model gemini-4-neon-medium
```

Commit the source article or edits, then run `git publish`. It prepares the committed `source` snapshot in a temporary worktree. Missing Chinese summaries and English translations or summaries are generated with agy. Existing descriptions are preserved. The first publish fills missing descriptions on historical posts. English articles and PNG/JPEG files changed since the remote revision are checked for punctuation or lossless compression, respectively. The build and bilingual checks run before creating at most one generated commit. A push failure leaves that commit on the local branch for retry. A direct push to `source` runs the read-only checks from `hk.pkl` on the outgoing commit.

The `description` field goes into the HTML head. The English article footer credits the model used for the body translation. Override the configured model per run with `BLOG_AI_MODEL`.

To rerun an individual step, substitute the article or image path:

```bash
uv run scripts/summarize.py --force content/posts/my-post.md
uv run scripts/translate.py --summary-only --force content/posts/my-post.md
uv run scripts/translate.py --force content/posts/my-post.md
uv run scripts/normalize_translation.py --force content/posts/my-post.en.md
uv run scripts/optimize_images.py --force static/images/my-image.png
```

The workflow builds Hugo, checks that `public/CNAME` exists, uploads `public/` as a GitHub Pages artifact, and deploys it. Do not commit `public/` or update `master` for deployment.

Manual dispatch is also available from the `Deploy GitHub Pages` workflow in GitHub Actions.

## GitHub Pages

Repository Pages source should be set to `GitHub Actions`, not a branch.

## New Post

```bash
hugo new content/posts/my-post.md
```
