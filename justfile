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

# Render a source image as a Polaroid WebP and ANSI PNG: just art art/ci-arcade/x.png public/assets/ci-arcade [crop-y]
art src out yoff="0":
    tools/zine-art.sh {{src}} {{out}} {{yoff}}
