# Blog reorganization

- Date: 2026-12-31
- Status: **draft, waiting on Viet's review**. Nothing here has been built.

## The short version

The migration out of `.local` already happened. What makes the site feel messy is
that two different things share one feed: essays Viet wrote, and quotes and links
he saved. Split them into **Writing** and **Clippings**, restore what the move from
Jekyll broke (search, images, excerpts, the about page), and make the build reject
the small mistakes that piled up.

## What is there today

| Finding | Evidence |
|---|---|
| `.local` is a leftover | 103 of its 104 files have the same body as the published post. The other is an early draft of the abs routine post. All 104 are in git history; one differs from its committed version only by a timezone suffix. |
| Most posts aren't original writing | Of 108 post files, about 29 are Viet's own writing and 78 are saved quotes, links or reposts. One is a duplicate. |
| There is no search | Listing `plugins: [blog]` turns off MkDocs' default search. The first post says the blog exists so things can be found by "searching for later". |
| Images are missing | 8 posts show raw `{% include ... %}` text where an image or video should be. Every image file is still on the `manny_abs_but_now_ruby_sucks` branch. |
| Excerpts don't work | 30 posts use Jekyll's `<!--break-->`. Material expects `<!-- more -->`, so list pages print those posts in full. |
| Categories have drifted | 25 of them, including `tech`/`techs`, `guide`/`guides`, `interview`/`interviewing` and `controversial`/`controvesial`. |
| Nothing introduces the site | The home page is one sentence. The old about page and the name "Viet's Logbook" were lost in the move. |
| Small leftovers | A duplicate post (`5-interview-questions` and `interview-questions` build to the same URL), a filename ending in ` copy.md`, filenames containing `?`, and a cookie banner on a site with no analytics. |

## Goals

1. A visitor can tell who Viet is and find his best writing from the home page.
2. Viet can find something he saved years ago.
3. Adding a post is one file in an obvious place, and mistakes fail the build.
4. No post is lost, and links to the current site keep working.

## Non-goals

- Rewriting or polishing old posts.
- A new visual theme.
- Changing generator now (see "Staying on MkDocs").
- Reviving the pre-2025 Jekyll URLs, which already return 404.
- Comments, analytics, newsletter, RSS.

## Approaches considered

**A. One feed, tidier categories.** Keep everything under `/blog/` and add a
`clippings` category. No URLs change and it is the least work. But the main feed
stays about three-quarters quotes, so the actual complaint remains.

**B. Two sections, Writing and Clippings (recommended).** Each gets its own feed,
archive and categories. Search covers both. Clippings move to new URLs, so they need
redirects.

**C. Move to another generator (Astro, Hugo) and redesign.** The most control over
the look. It means a second migration while the first is still unfinished, and the
sorting work is the same anyway.

B fixes the real problem without another migration. A throwaway build with the
installed versions confirmed that two blog sections, search, per-post image folders
and a category allow-list all work together.

## Design

### Site map

```
Viet's Logbook
├── Home         who I am, a few picks, latest writing
├── Writing      /blog/...        URLs unchanged
├── Clippings    /clippings/...   quotes, links, reposts
└── About        restored from the Jekyll site
```

### Home page

```
  Viet's Logbook                    Writing  Clippings  About  [search]
  ---------------------------------------------------------------------
  Hi, I'm Viet. <one or two sentences>

  Start here
    The data recovery                       2022
    Letter to an incoming CS undergrad      2023
    Betrayal is insidious                   2025
    Total Engineering                       2026

  All writing ->        Things I've saved ->
```

"Start here" is a list kept by hand. The four picks are placeholders for Viet to
change.

### Files

```
docs/
├── index.md
├── about.md
├── assets/lego_me.png
├── blog/
│   ├── index.md
│   └── posts/
│       ├── 2023-02-13-obsession.md             text only: one file
│       └── 2022-10-28-the-data-recovery/       has images: a folder
│           ├── index.md
│           └── not_my_problem.gif
└── clippings/
    ├── index.md
    └── posts/
journal/                                        working notes, not on the site
└── 2026-12-31-blog-reorganization/DESIGN.md
```

- Images live beside the post that uses them, never in a shared assets folder.
- Filenames are `YYYY-MM-DD-lowercase-words`, without `?`, `'` or spaces. Post URLs
  come from the date and title, so renaming files does not change them.
- The site build ignores `journal/`, but the GitHub repo is public, so anyone can
  read it there.

### Post format

```yaml
---
title: "The data recovery"
date: 2022-10-28 23:20:06
categories: [tech]
---
```

- One category per post, two at most.
- `layout` goes away. Unfinished posts use `draft: true`.
- Anything longer than about 150 words gets a `<!-- more -->` marker.

### Categories

| Section | Allowed | Absorbs |
|---|---|---|
| Writing | `tech`, `career`, `personal`, `society`, `guides` | `techs`, `interview`, `work`, `business`, `thoughts`, `guide` |
| Clippings | `tech`, `career`, `society`, `history`, `money`, `life` | `netsec`, `engineering`, `jekyll`, `geopolitics`, `law`, `education`, `charity`, `emotional` |

`quotes` goes away because the section now says it. `controversial` goes away because
it describes the reaction and not the topic. Posts left with no category are assigned
one by hand. `categories_allowed` makes any other value a build error.

### Which posts go where

The test: **is it mostly Viet's own words?** If so it is Writing, even when it is
short. These 29 are Writing, and every other post is a Clipping:

| Category | Posts |
|---|---|
| tech | 5 interview questions; 5 interview questions: C++, Area 2; how do you database?; scaling with openvpn; niche tech in film; Rob of Cinelabs; the data recovery; the database discovery; Total Engineering |
| career | bombed interview 1; fintech 1 interview; Letter to an incoming CS Undergrad; Betrayal is insidious |
| personal | Linh is Lovely; Starting a log; today sucks; tommorow I wont remember her; comparison is the thief of joy 2; a few thoughts today; GF on UNSC; Frodo; binge; experimental films with Linh p1; obsession; Thoughts about routine |
| society | international developer after 1 year; VN - English as a global language (his translation); society is not ready 2 |
| guides | Best Abs Routine of All Time |

### Repairs

- Turn on search and top navigation tabs.
- Restore images from the old branch into post folders, with their captions.
- Replace the YouTube includes with embeds.
- Convert `<!--break-->` to `<!-- more -->`.
- Delete the duplicate `2021-08-11-interview-questions.md`.
- Remove the cookie banner.
- Redirect each moved clipping from `/blog/...` to `/clippings/...` with
  `mkdocs-redirects`, the only new dependency.
- Delete `.local/` and its `.gitignore` line, last, once everything else is checked.

### Staying on MkDocs

Material for MkDocs is in maintenance mode, and its 9.8.0 release notes give an end
of life of 2027-05-05. Its team now builds Zensical, whose docs say it reads
`mkdocs.yml` and supports the blog plugin. So the site stays on the pinned versions
for now, and the content stays plain Markdown to keep a later move cheap. Whether
Zensical supports two blog sections and redirects is **not verified**, and should be
checked before that move.

## Order of work

Each step is its own commit and leaves a site that builds.

1. **Repair:** search, excerpts, images, videos, duplicate, filenames, cookie banner.
2. **Sort:** create Clippings, move posts, fix categories, add redirects.
3. **Introduce:** home page, about page, site name.
4. **Clean up:** README with the "add a post" steps, then delete `.local/`.

Step 1 is worth publishing even if the rest changes.

## How we know it worked

- `mkdocs build --strict` passes.
- 107 posts are built: 29 in Writing and 78 in Clippings.
- No built page contains `{% include`.
- Every post URL in today's sitemap still loads or redirects.
- Searching for "Kafka" finds "a bad mood".
- A post with a misspelled category fails the build.

## Open questions for Viet

1. Who is the site for: mainly visitors, or mainly Viet looking things up? This
   design leads with Writing. If it's mainly for Viet, the home page should lead with
   search and recent clippings.
2. Should any old posts come down? Several are from 2021-22 and quote political
   arguments, name employers, or repost whole articles. The default is to keep all of
   them. Anything removed from the site would still be in the public git history.
3. Is "Viet's Logbook" the right name to bring back?
