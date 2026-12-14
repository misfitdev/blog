import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";
import { sectionSlugs } from "./data/sections";

const posts = defineCollection({
  loader: glob({ pattern: "**/*.{md,mdx}", base: "./src/content/posts" }),
  schema: z.object({
    title: z.string(),
    date: z.coerce.date(),
    description: z.string(),
    section: z.enum(sectionSlugs),
    topics: z.array(z.string()).default([]),
    toc: z.boolean().default(false),
    draft: z.boolean().default(false),
  }),
});

export const collections = { posts };
