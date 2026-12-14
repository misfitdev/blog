import { getCollection, type CollectionEntry } from "astro:content";
import { sections, type SectionSlug } from "../data/sections";

export type Post = CollectionEntry<"posts">;

const COVER_MAX = 4;

export async function allPosts(): Promise<Post[]> {
  const posts = await getCollection("posts", (p) => import.meta.env.DEV || !p.data.draft);
  return posts.sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
}

export function coverStories(posts: Post[]): Post[] {
  return posts.slice(0, COVER_MAX);
}

export function bySection(posts: Post[]) {
  return sections.map((section) => ({
    section,
    posts: posts.filter((p) => p.data.section === section.slug),
  }));
}

export function postsIn(posts: Post[], slug: SectionSlug): Post[] {
  return posts.filter((p) => p.data.section === slug);
}

export function topicSlug(topic: string): string {
  return topic.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
}

export function byTopic(posts: Post[]) {
  const map = new Map<string, Post[]>();
  for (const p of posts) {
    for (const t of p.data.topics) {
      map.set(t, [...(map.get(t) ?? []), p]);
    }
  }
  return [...map.entries()]
    .sort(([a], [b]) => a.localeCompare(b))
    .map(([topic, list]) => ({ topic, slug: topicSlug(topic), posts: list }));
}

const longDate = new Intl.DateTimeFormat("en-US", { dateStyle: "long", timeZone: "UTC" });
const shortDate = new Intl.DateTimeFormat("en-US", { month: "short", day: "numeric", timeZone: "UTC" });

export const formatDate = (d: Date) => longDate.format(d);
export const formatShortDate = (d: Date) => shortDate.format(d);
export const isoDate = (d: Date) => d.toISOString().slice(0, 10);
