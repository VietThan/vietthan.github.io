# vietthan.github.io

Viet's Logbook, built with [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/setup/setting-up-a-blog/).

## Add a post

```shell
scripts/new-post "Some title"                         # mostly my own words
scripts/new-clipping "Some title" -u https://...      # mostly quotes or links
```

Each asks for a category, then prints the file it made. Options for both:

- `-c tech`: set the category without being asked
- `-i`: make a folder, so images can sit beside the text
- `-d`: make it a draft, which stays off the published site
- `-e`: open it in `$EDITOR`

In a longer post, put `<!-- more -->` where the preview should stop.

The scripts need the venv from "Run locally". To add a post by hand, create
`docs/blog/posts/YYYY-MM-DD-some-title.md` (or `docs/clippings/posts/...`) starting with:

```yaml
---
title: "Some title"
date: 2026-12-31
categories: [tech]
---
```

The allowed categories are listed in `mkdocs.yml`; any other fails the build.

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
