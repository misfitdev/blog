import rss from "@astrojs/rss";
import type { APIContext } from "astro";
import { allPosts } from "../lib/posts";
import { sectionBySlug } from "../data/sections";

export async function GET(context: APIContext) {
  const posts = await allPosts();
  return rss({
    title: "Notes from Misfit Development",
    description: "The Misfit Development zine: essays, project write-ups, satire, and fixes.",
    site: context.site!,
    trailingSlash: true,
    items: posts.map((post) => ({
      title: post.data.title,
      description: post.data.description,
      pubDate: post.data.date,
      link: `/${post.id}/`,
      categories: [sectionBySlug(post.data.section).name, ...post.data.topics],
    })),
  });
}
