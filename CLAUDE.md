# yogic-tools: working notes for Claude

Static GitHub Pages site (no build, no CI) for Yogic Approach's public
browser tools. Every page here is **live and public**: change it through a branch and a PR.

## Facts to start from (checked 2026-12-24)

- Pages serves `main` at `/`: <http://yogicapproach.com/yogic-tools/>. The repo has no CNAME of
  its own; it sits under the org's `yogicapproach.com` domain.
- Tracked content: `index.html`, `syp/index.html`, `syp/syp-companion/{index,privacy}.html`,
  `syp/syp-companion/assets/*.png`, `scripts/*.py`, `tests/*.py`, `README.md`, this file.
- The extension source is **not here**. It is in the `syp-companion` repo
  (the local `syp-companion` checkout; its
  `docs/EXTENSION-PUBLISHING.md` is the store-submission playbook). Read it, do not edit it from here.
- Releases (zips + `SHA256SUMS`, tag `syp-companion-v<version>`) are published **on this repo's**
  Releases page. Latest at the time of writing: `syp-companion-v0.8.3`.

## Rules

1. **The privacy page and the store listings change together.** `syp/syp-companion/privacy.html`
   is the policy URL both store listings point to. If a new extension version stores or sends
   anything new, update it, and the date on it, in a PR that is merged *before* the store upload.
   To find what a version stores, grep its source for `chrome.storage` and `fetch(`, and
   for the wrappers around them: `storageSet(`, `relayFetchJson(` and `relayMessage(`.
2. **Name no store version on the install page** (`syp/syp-companion/index.html`): it goes stale.
   The zip's version may stand there as "(version X)" and must be the latest release here;
   `python scripts/check_version_drift.py` fails when it is not. The stores can be ahead of the zip.
3. **A page with a `noindex` robots meta tag is unlisted on purpose.** Do not link to it, name it in
   the guide files, add a sitemap entry, or remove the tag.
4. **Each page carries its own colour tokens** (inline `<style>`). Do not restyle or extract a shared
   stylesheet until the site-root design is settled; it would be done twice.
5. Do not push to `main` or merge; open a draft PR. A change to the privacy page or an install
   link is "ready to test" for KA, not self-closed.
6. `graphify-out/` and `.gh-offline-sync/` are ignored by `.gitignore`.

## Checking a change

Run `python -m unittest discover -s tests` (standard library only) from the repo root. Then open
the changed file in a browser, and after merge check the live URL
(`curl -sI http://yogicapproach.com/yogic-tools/<path>` should be `200`).
