# vietthan.github.io

Viet's Logbook, built with [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/setup/setting-up-a-blog/).

## Add a post

1. Pick a section:
    - `docs/blog/posts/` for **Writing**: mostly my own words
    - `docs/clippings/posts/` for **Clippings**: mostly quotes or links
2. Create `YYYY-MM-DD-some-title.md`. If it has images, create
   `YYYY-MM-DD-some-title/index.md` and put the images beside it.
3. Start the file with:

    ```yaml
    ---
    title: "Some title"
    date: 2026-12-31
    categories: [tech]
    ---
    ```

    The allowed categories are listed in `mkdocs.yml`; any other fails the build. Add
    `draft: true` to keep a post off the published site.

4. In a longer post, put `<!-- more -->` where the preview should stop.

A post's URL comes from its `date` and `title`, so changing either one breaks old links.

## Run locally

```shell
python3.11 -m venv venv
venv/bin/python -m pip install -r requirements.txt
venv/bin/mkdocs serve
```

## Publish

```shell
venv/bin/mkdocs build --strict
venv/bin/mkdocs gh-deploy
```

This builds the site and pushes it to the `gh-pages` branch.

## Working notes

`journal/` holds design notes and plans. It isn't part of the site, but this repo is public.
