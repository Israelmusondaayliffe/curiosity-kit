# tweet: category module (search-driven)

**Retrieve a real post → animate the tweet card.** Grounded in an actual post (via an authorized connector or user-supplied post data; no tweet search tool is bundled here). ~4–8s.

## Asset sourcing

See [asset-first sourcing](../../phases/source/guide.md). Use an authorized connector, browser capture, or user-supplied tweet URL/data → tweet: author, handle, avatar, text, timestamp, metrics (likes/reposts). `asset_needs`: `{ kind: tweet, query|source, treatment: none }`. Freeze the avatar + any embedded media.

## Vocabulary / leans on

- Block: registry **`x-post`** (animated X/Twitter post card overlay with engagement metrics): reuse it directly when installed/authorized.
- Primitives: card slide/scale-in · text type-on / line reveal · avatar pop · metrics **count-up** · optional emphasis on a keyword.

## Build (reuse-first)

Reuse `x-post` when installed (or run the resolved locally installed `<hyperframes-cli> add x-post` only with explicit user authorization; otherwise hand-author) → fill author / handle / avatar / text / metrics from the resolved tweet; animate the card in, type-on the text (or line-by-line reveal), count-up the metrics. Frozen project-local avatar/media (never a remote URL). `export: alpha-overlay` if it's meant to sit over other footage.
