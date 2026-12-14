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
