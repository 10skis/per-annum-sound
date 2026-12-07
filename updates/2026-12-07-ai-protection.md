# v0.180: AI protection

| Field | Value |
|---|---|
| Date | 2026-12-07 |
| Version | v0.180 |

## Change
Robert asked to keep AI from taking the work, and chose the licence and crawler block (not a private repo, which would need GitHub Pro for Pages).

| Piece | Where |
|---|---|
| All-rights-reserved licence, naming AI training and datasets | `LICENSE` |
| `noai, noimageai` robots meta tag | `app/static/index.html` head |
| robots.txt turning away about 30 AI crawlers (OpenAI, Anthropic, Common Crawl, Google-Extended, Apple, Perplexity, Meta, ByteDance and others); ordinary search stays allowed | new repo `10skis/10skis.github.io`, served at https://10skis.github.io/robots.txt |

## Limits
Crawlers that ignore robots.txt aren't stopped, and the repo itself on github.com is under GitHub's own crawling rules. The licence is the legal backstop. The served app is still readable by anyone who opens it.
