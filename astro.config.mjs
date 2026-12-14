import { defineConfig } from "astro/config";
import mdx from "@astrojs/mdx";

export default defineConfig({
  site: "https://blog.misfit.dev",
  trailingSlash: "always",
  integrations: [mdx()],
  redirects: {
    "/tags/": "/topics/",
  },
  markdown: {
    syntaxHighlight: { type: "shiki", excludeLangs: ["mermaid"] },
    shikiConfig: { theme: "github-light" },
  },
  vite: {
    // Mermaid's lazy-loaded layout engines exceed the default limit; they only load on pages with diagrams.
    build: { chunkSizeWarningLimit: 2000 },
  },
});
