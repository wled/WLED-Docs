import { fileURLToPath } from "node:url";
import { unified } from "@astrojs/markdown-remark";
import starlight from "@astrojs/starlight";
import { defineConfig } from "astro/config";
import { rehypeHeadingSlugs } from "./src/lib/rehype-heading-slugs.mjs";
import { sidebar } from "./src/sidebar.mjs";

const analyticsId = "G-QSVCRSVM18";

export default defineConfig({
  site: "https://kno.wled.ge",
  // Old page -> new page. Keys and values are URL paths.
  redirects: {
    "/advanced/compile-analog": "/advanced/compiling-wled/",
    "/advanced/compile-wled": "/advanced/compiling-wled/",
    "/basics/compiling-wled": "/advanced/compiling-wled/",
    "/interfaces/blynk": "/advanced/home-automation/",
  },
  vite: {
    resolve: {
      alias: { "@components": fileURLToPath(new URL("./src/components", import.meta.url)) },
    },
  },
  markdown: {
    // The heading plugin needs the unified (remark/rehype) processor instead of Astro's default
    processor: unified({
      smartypants: false, // keep quotes and dashes as typed, they often belong to commands
      rehypePlugins: [rehypeHeadingSlugs],
    }),
  },
  integrations: [
    starlight({
      title: "WLED",
      description: "Documentation for WLED, the open source firmware for ESP32 boards that controls addressable LEDs.",
      favicon: "/assets/images/ui/aircoookie/blurple.png",
      customCss: ["./src/styles/custom.css"],
      components: {
        Footer: "./src/components/Footer.astro",
        Hero: "./src/components/Hero.astro",
        SiteTitle: "./src/components/SiteTitle.astro",
        SocialIcons: "./src/components/SocialIcons.astro",
      },
      // Also apply callouts and heading links to the pages in docs/
      markdown: { processedDirs: ["./docs"] },
      editLink: { baseUrl: "https://github.com/wled/WLED-Docs/edit/main/" },
      // GitHub is added by the SocialIcons component
      social: [
        { icon: "discord", label: "Discord", href: "https://discord.gg/QAh7wJHrRM" },
        { icon: "discourse", label: "Forum", href: "https://wled.discourse.group/" },
      ],
      sidebar,
      pagination: false,
      head: [
        {
          // Open external links in a new tab
          tag: "script",
          content: `document.addEventListener("DOMContentLoaded", () => {
            for (const link of document.links) {
              if (link.protocol.startsWith("http") && link.hostname !== location.hostname) {
                link.target = "_blank";
                link.rel = "noopener noreferrer";
              }
            }
          });`,
        },
        // Analytics only on the deployed site, not in local or pull request builds
        ...(process.env.DEPLOY_ANALYTICS === "true"
          ? [
              { tag: "script", attrs: { async: true, src: `https://www.googletagmanager.com/gtag/js?id=${analyticsId}` } },
              {
                tag: "script",
                content: `window.dataLayer = window.dataLayer || [];
                  function gtag() { dataLayer.push(arguments); }
                  gtag("js", new Date());
                  gtag("config", "${analyticsId}");`,
              },
            ]
          : []),
      ],
    }),
  ],
});
