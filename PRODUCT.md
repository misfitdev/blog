# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Developers and curious people who click "Notes" on misfit.dev. Notes also serves as a public portfolio for employers and collaborators. Write for both groups as peers: personal and wry, never pitched.

## Product Purpose

Notes is the Misfit Development zine, published at `blog.misfit.dev`. The apex is the show flyer, with projects as "the lineup". Notes is the photocopied zine from the merch table. It collects essays, project write-ups, satire, and how-tos so they stay organized as the archive grows.

## Capabilities and Constraints

- Astro static site, Node pinned with mise. A GitHub Actions workflow builds it and deploys the output to GitHub Pages. It also builds locally with Docker.
- Sections are a fixed, ordered list in `src/data/sections.ts`. Each post declares one `section:`. The section order never changes, and posts inside a section are listed newest first.
- The home page is a contents page. It starts with 2–4 of the newest posts as featured cover stories, followed by every section, including empty ones, which show a "coming soon" line.
- A separate reverse-chronological feed exists but is not the default view.
- `topics` are cross-cutting tags, separate from sections.
- Only the favicon (`public/assets/misfit/favicon.svg`) is shared with the apex repo.

## Brand Commitments

- The name is Misfit Development, and the zine is "Notes". The apex nav label "Notes" links here.
- The world is a punk show: the flyer is the apex and the zine is Notes. They are the same scene but different objects, so the zine never reuses the flyer's fonts, pink, paper, or torn edges.
- The zine look mashes up Sniffin' Glue (felt-tip marker headlines, typewriter body, dotted rules), Punk Magazine (the lumpy hand-drawn "NOTES" wordmark), Maximum Rocknroll (newsprint listings in dense justified columns, white-on-black strips), and riot grrrl zines (ballpoint notes, arrows, stars). Black ink only, no accent color.
- Sections use zine names: Dispatches (essays), Liner Notes (project write-ups), Prank Calls (satire), Repair Manual (how-tos).

## Evidence on Hand

- One post: `src/content/posts/the-ci-arcade.md` (satire).
- No other content. Never fabricate posts, issue numbers, or dates.

## Product Principles

1. Organized before chronological: readers browse by section and use the timeline as a secondary view.
2. The zine look frames the reading but never gets in its way. Article bodies stay clean.
3. Treat every reader as a peer.
