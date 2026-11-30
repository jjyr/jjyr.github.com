# AGENTS.md

Maintain a minimal bilingual personal site and blog built with Hugo.

## Development and deployment

- Work on `source`, the default branch. Preview with `hugo server -D` and verify with `hugo --minify`.
- Push Hugo source only. GitHub Actions deploys the Pages artifact from `source`. Preserve `CNAME` in the published output and keep generated files out of Git.
- Leave `archive` as the frozen Jekyll snapshot and `master` as the legacy build snapshot. Do not migrate Jekyll content or merge `master` into `source`.

## Pages and style

- The home page shows a short bio with project information, GitHub, email, RSS, and the latest posts. Keep projects in the bio.
- List all posts on `/posts/` in reverse chronological order on one page. Put titles first and show dates in smaller, muted text using `YYYY-MM-DD`. Keep post pages narrow for reading.
- Keep the plain, text-first, 80s-style design. Prefer HTML and minimal CSS, use JavaScript sparingly, and avoid cards, shadows, and heavy effects.
- Use a free sans-serif font with Chinese support for body text and monospace for inline code and code blocks.
- Add comments, search, tags, or categories only when explicitly requested.

## Posts and translations

- Use minimal YAML front matter with `title`, `date` (including time and UTC offset), and `draft`. See `archetypes/default.md` for the template.
- When generating or regenerating an English post with `scripts/translate.py`, select the model with `--model` and record its identifier in the translated `.en.md` front matter as `translation_model`.
- Before saving a translation, run its title and Markdown prose through `scripts/normalize_translation.py` to replace em dashes (`—`) with hyphens (`-`).
- On translated post pages, render “Translated from Chinese by <model>.” after the body and before post navigation. Use the existing blockquote style with its thin left border and secondary text color.
- Omit the credit on original posts and on translations with no recorded model. Only backfill a model identifier when the model used for that translation can be verified.
