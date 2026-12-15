default:
    @just --list

# Install dependencies
install:
    npm ci

# Dev server with live reload
dev:
    npx astro dev

# Type-check and build to dist/
build:
    npm run build

# Serve the built site
preview:
    npx astro preview

# Build and run the production container on :4000
docker:
    docker build -t misfit-notes . && docker run --rm -p 4000:4000 misfit-notes

# Build the CI Arcade BBS screens and their Polaroids (needs ansilove)
arcade:
    python3 -I tools/ansi-screens.py art/ci-arcade
    for f in art/ci-arcade/*.ans; do ansilove -q -o "${f%.ans}-ansi.png" "$f" >/dev/null; done
    tools/crt-shot.sh art/ci-arcade/ci-arcade-home-ansi.png build/ci-arcade-home.png art/ci-arcade/ci-arcade-home.png
    tools/crt-shot.sh art/ci-arcade/ci-arcade-queue-force-issue-ansi.png build/ci-arcade-queue-force-issue.png
    tools/crt-shot.sh art/ci-arcade/ci-arcade-leaderboard-finance-ansi.png build/ci-arcade-leaderboard-finance.png
    tools/zine-art.sh build/ci-arcade-home.png public/assets/ci-arcade 60
    tools/zine-art.sh build/ci-arcade-queue-force-issue.png public/assets/ci-arcade
    tools/zine-art.sh build/ci-arcade-leaderboard-finance.png public/assets/ci-arcade
