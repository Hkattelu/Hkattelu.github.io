# Hkattelu.github.io

My personal corner of the internet.

You can visit at [https://hkattelu.com](https://hkattelu.com).

* The main page was handcrafted by me
* The blog is built using hugo with the [digio theme](https://github.com/danapixels/digio-theme)

### Local development

You can serve a local instance of this app with:

```bash
cd hugo && hugo serve
```

### Publishing a post with images

Put the post in `hugo/content/posts/` and give it a unique `slug` in its
front matter. Its address will be `https://hkattelu.com/blog/<slug>/` and the
site will add that address as its canonical URL.

For a post with PNGs, create a folder such as
`hugo/content/posts/my-post/`, put the article in `index.md`, and put its
images in the same folder. In the article, refer to each image by filename:

```markdown
---
title: "My post"
date: 2026-12-26
slug: "my-post"
draft: false
---

![A description of what the graph shows](graph.png)
```

Images scale to the article width without being cropped. For a detailed graph,
link the image to itself so readers can open the full-size PNG:

```markdown
[![A description of what the graph shows](graph.png)](graph.png)
```

Alternatively, place images under `hugo/static/images/` and reference them
with a root-relative path such as `/images/graph.png`. Use descriptive alt text
and explain a graph's important findings in the article. Run `hugo serve` as
shown above to preview the post before publishing.

---
The homepage opens with the game-style menu. Select About Me to read the introduction. The longer bio lives in `hugo/content/me.md`; keep it consistent with `hugo/layouts/index.html` and the studio founder page.
