# knoWLEDge

The official documentation page for the WLED project!  
[To live page](https://kno.wled.ge)
  
Community improvements are encouraged! Just click the little pencil mark on the page you'd like to change and submit a pull request.  
If you'd like to do more advanced changes (e.g. adding a page), the [Starlight documentation](https://starlight.astro.build/) is very helpful.

### Images

If possible, it is preferable to store image content within this repository at `/public/assets/images/content`. With external links, there is always a chance that the resource is deleted accidentally by the external hoster.

### How to add a new page

Let's say you want to add a page called `My New Page` to the `Basics` section.

  1. Create the file `docs/basics/my-new-page.md`. You can use another `.md` file as an example. It must start with these lines:
     ```
     ---
     title: My New Page
     ---
     ```

  2. Open `src/sidebar.mjs` and add a line where the page should show up in the menu:
     ```js
     { label: "My New Page", slug: "basics/my-new-page" },
     ```

That's it! The page is now available at `/basics/my-new-page/`.

### How to add a new section

Add a group to `src/sidebar.mjs` and list its pages in `items`:

```js
{
  label: "My Section",
  items: [
    { label: "My New Page", slug: "basics/my-new-page" },
  ],
},
```

### How to preview the documentation locally

You'll need a local copy of this repository (via `git clone https://github.com/wled/WLED-Docs` or by downloading the sources). Then use one of these options from the `WLED-Docs` folder:

**Node.js** ([version 24](https://nodejs.org/) or newer):
```bash
npm ci
npm run dev
```

**Docker:**
```bash
docker build -t wled-docs .
docker run --rm -it -p 4321:4321 -v ${PWD}/docs:/site/docs -v ${PWD}/src:/site/src -v ${PWD}/public:/site/public wled-docs
```

Then visit <http://localhost:4321>.

The page reloads when you save a change. Use <kbd>Ctrl-C</kbd> to stop the server. Search only works in the full build: run `npm run build`, then `npm run preview`.
