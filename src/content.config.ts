import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { docsSchema } from "@astrojs/starlight/schema";

export const collections = {
  docs: defineCollection({
    // Pages live in docs/ instead of the Starlight default src/content/docs/
    loader: glob({
      base: "./docs",
      pattern: "**/[^_]*.{md,mdx}",
      // Use file paths as URLs unchanged. By default, Astro lowercases them and strips dots,
      // which would break links to pages such as /advanced/HUB75/ and /interfaces/e1.31-dmx/.
      generateId: ({ entry }) => entry.replace(/\.mdx?$/, "").replace(/\/index$/, ""),
    }),
    schema: docsSchema(),
  }),
};
