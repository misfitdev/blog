# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Developers and curious people who click "Notes" on misfit.dev. Notes also serves as a public portfolio for employers and collaborators. Write for both groups as peers: personal and wry, never pitched.

## Product Purpose

Notes is the Misfit Development zine, published at `blog.misfit.dev`. The apex is the show flyer, with projects as "the lineup". Notes is the photocopied zine from the merch table. It collects essays, project write-ups, satire, and how-tos so they stay organized as the archive grows.

## Capabilities and Constraints

- Jekyll 4 with `jekyll-toc`. Deploys through GitHub Pages (`actions/jekyll-build-pages`) and builds locally with Docker. Only plugins on the GitHub Pages allowlist are available.
- Sections are a fixed, ordered list in `_data/sections.yml`. Each post declares one `section:`. The section order never changes, and posts inside a section are listed newest first.
- The home page is a contents page. It starts with 2–4 of the newest posts as featured cover stories, followed by every section, including empty ones, which show a "coming soon" line.
- A separate reverse-chronological feed exists but is not the default view.
- `categories` stay as cross-cutting topics.
- Shared assets (`assets/misfit/`) are copied from the apex repo. Intentional changes go to both repos.

## Brand Commitments

- The name is Misfit Development, and the zine is "Notes". The apex nav label "Notes" links here.
- The world is a punk show: the flyer is the apex and the zine is Notes. It includes a small stencil-lettering nod to The Misfits.
- Sections use zine names: Dispatches (essays), Liner Notes (project write-ups), Prank Calls (satire), Repair Manual (how-tos).

## Evidence on Hand

- One post: `_posts/2025-08-12-the-ci-arcade.md` (satire).
- No other content. Never fabricate posts, issue numbers, or dates.

## Product Principles

1. Organized before chronological: readers browse by section and use the timeline as a secondary view.
2. The zine look frames the reading but never gets in its way. Article bodies stay clean.
3. Treat every reader as a peer.
