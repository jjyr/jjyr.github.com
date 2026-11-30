# JJy Minimal Hugo Site

## Branch Strategy

- `archive`: frozen legacy Jekyll snapshot
- `source`: default branch, Hugo source only
- `master`: legacy generated static output snapshot

Do not merge `master` back into `source`.

## Local Development (source)

```bash
mise run preview
```

## Build

```bash
mise run build
```

Generated files are written to `public/`. Run `mise run check` to verify bilingual content and build into a temporary directory.

## Deploy

Install mise, then set up the pinned tools and Git commands in each clone:

```bash
mise install
mise run setup
```

Log in to agy and choose a translation model with `mise exec -- agy models`. For example:

```bash
git config --local blog.model gemini-4-neon-medium
```

Commit the source article or edits, then run `mise run publish` (or `git publish`). It prepares the committed `source` snapshot in a temporary worktree. Missing Chinese summaries and English translations or summaries are generated with agy. Existing descriptions are preserved. The first publish fills missing descriptions on historical posts. English articles and PNG/JPEG files changed since the remote revision are checked for punctuation or lossless compression, respectively. The build and bilingual checks run before creating at most one generated commit. A push failure leaves that commit on the local branch for retry. A direct push to `source` runs the read-only checks from `hk.pkl` on the outgoing commit.

The `description` field goes into the HTML head. The English article footer credits the model used for the body translation. Override the configured model per run with `BLOG_AI_MODEL`.

To rerun an individual step, substitute the article or image path:

```bash
mise run summarize -- --force content/posts/my-post.md
mise run translate -- --summary-only --force content/posts/my-post.md
mise run translate -- --force content/posts/my-post.md
mise run normalize -- --force content/posts/my-post.en.md
mise run optimize-images -- --force static/images/my-image.png
```

The Pages workflow caches mise and the pinned Hugo Extended installation across runs. Publishing tools run locally. The workflow builds the site, checks that `public/CNAME` exists, uploads `public/` as a GitHub Pages artifact, and deploys it. Do not commit `public/` or update `master` for deployment.

Manual dispatch is also available from the `Deploy GitHub Pages` workflow in GitHub Actions.

## GitHub Pages

Repository Pages source should be set to `GitHub Actions`, not a branch.

## New Post

```bash
mise run new content/posts/my-post.md
```
