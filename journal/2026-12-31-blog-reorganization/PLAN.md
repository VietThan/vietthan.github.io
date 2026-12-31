# Plan: split the blog into Writing and Clippings

Built for visitors first. Details are in [DESIGN.md](DESIGN.md). I'll work on a branch, with one commit per step, and each step must pass `mkdocs build --strict`.

## 0. Set up
- Mark the design approved (option B, visitors first) and commit it.
- Save today's list of live post URLs, to check against at the end.

## 1. Repair what the Jekyll move broke
- In `mkdocs.yml`, turn on search and top tabs, and remove the cookie banner.
- Change `<!--break-->` to `<!-- more -->` in 30 posts, and add it to long posts that have no cutoff.
- Restore the images from the old Ruby branch into a folder beside each post, keeping captions. Replace the two YouTube includes with embeds.
- Delete the duplicate `2021-08-11-interview-questions.md`.
- Rename files containing `?`, `'`, or ` copy`. Titles stay the same, so URLs do too.

## 2. Split the posts
- Create `docs/clippings/` as a second blog section, and label `/blog/` "Writing".
- Move the 78 clippings. The 29 Writing posts listed in the design stay put.
- Clean up each post's header: drop `layout`, and use only the new categories. I'll assign the leftover `quotes` and `thoughts` posts by hand and show you that list.
- Turn on the category allow-list, so a typo fails the build.
- Redirect the 78 old URLs with `mkdocs-redirects`. I haven't tested it with blog posts, so I'll try one first; the fallback is a small build hook.

## 3. Introduce the site
- Build the home page: short intro, four "Start here" picks, then links to Writing and Clippings.
- Restore the About page from the Jekyll site, and rename the site "Viet's Logbook".

## 4. Check and clean up
- Confirm 29 + 78 posts, no leftover `{% include`, every saved URL loads or redirects, and search finds "Kafka".
- Look through the main pages in a browser, in light and dark mode.
- Add "how to add a post" to the README, then delete `.local/` and its ignore line.

## Your call
- I'll keep every old post online unless you name ones to remove.
- The picks are The data recovery, Letter to an incoming CS undergrad, Betrayal is insidious, and Total Engineering. Swap any you like.
- The old About text says you're in the US "until they kick me out I guess". Please send any updates; otherwise I'll restore it as is.
- I won't merge, push or deploy until you've seen it running locally.
