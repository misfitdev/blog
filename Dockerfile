# syntax=docker/dockerfile:1

FROM node:24-alpine AS deps
WORKDIR /site
COPY package.json package-lock.json ./
RUN npm ci

FROM node:24-alpine AS builder
WORKDIR /site
COPY --from=deps /site/node_modules ./node_modules
COPY . .
RUN npx astro build --outDir /dist

FROM golang:1.23-alpine AS server
WORKDIR /app
COPY _docker/serve.go main.go
RUN CGO_ENABLED=0 GOOS=linux go build -ldflags="-s -w" -o server main.go

FROM gcr.io/distroless/static-debian12
COPY --from=server /app/server /server
COPY --from=builder /dist /srv
EXPOSE 4000
ENTRYPOINT ["/server"]
