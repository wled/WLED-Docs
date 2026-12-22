import { visit } from "unist-util-visit";

// Mirrors the default slugify function of Python-Markdown's toc extension
function slugify(text) {
  return text
    .normalize("NFKD")
    .replace(/[^\x00-\x7F]/g, "")
    .replace(/[^\w\s-]/g, "")
    .trim()
    .toLowerCase()
    .replace(/[-\s]+/g, "-");
}

/**
 * Gives headings the same ids as the former MkDocs site, so existing deep links keep working.
 * Astro keeps ids that are already set and also uses them for the table of contents.
 */
export function rehypeHeadingSlugs() {
  return (tree) => {
    const used = new Set();
    visit(tree, "element", (node) => {
      if (!/^h[1-6]$/.test(node.tagName) || node.properties?.id) return;
      let text = "";
      visit(node, (child) => {
        if (child.type === "text" || child.type === "mdxTextExpression") text += child.value;
      });
      const base = slugify(text);
      let id = base;
      // Python-Markdown numbers duplicates _1, _2, ... and starts there for empty ids
      for (let i = 1; !id || used.has(id); i++) id = `${base}_${i}`;
      used.add(id);
      node.properties = { ...node.properties, id };
    });
  };
}
