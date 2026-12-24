# yogic-tools

Browser tools from [Yogic Approach](https://yogicapproach.com), published as a static site at
<http://yogicapproach.com/yogic-tools/> (GitHub Pages, branch `main`, folder `/`; no build step).

## What is here

| Page | Path in this repo | Live URL |
|---|---|---|
| Tools landing page | `index.html` | <http://yogicapproach.com/yogic-tools/> |
| SYP tools group | `syp/index.html` | <http://yogicapproach.com/yogic-tools/syp/> |
| SYP Companion install page | `syp/syp-companion/index.html` | <http://yogicapproach.com/yogic-tools/syp/syp-companion/> |
| SYP Companion privacy policy | `syp/syp-companion/privacy.html` | <http://yogicapproach.com/yogic-tools/syp/syp-companion/privacy.html> |
| Store listing images | `syp/syp-companion/assets/` | store listings; the icon is also used by the SYP pages |
| Checks | `scripts/`, `tests/` | run `python -m unittest discover -s tests` |

## SYP Companion

A browser extension (Chrome, Edge, Firefox) that adds a bar to the Satyam Yoga Prasad site.
Its **source code is not here**: it lives in the separate `syp-companion` repo. This repo only
publishes the install page, the privacy policy, and the zip builds attached to
[Releases](https://github.com/yogicapproach/yogic-tools/releases) (tags `syp-companion-v<version>`).

People normally install from the stores (Firefox Add-ons, Chrome Web Store; Edge users use the
Chrome listing). The browser updates a store install by itself. A zip from Releases is the
manual alternative and does not update itself.

The Firefox Add-ons and Chrome Web Store listings link to this site for their **privacy policy**
and to this repo's issues for support. The Firefox listing also has the install page as its homepage.

## Keeping it true

- The install page should name no store version, because it goes stale. The zip's version may stand
  there and must match the latest release: `python scripts/check_version_drift.py` checks it.
- The privacy page describes what the extension stores. A new version that stores or sends
  anything new needs `privacy.html` updated **before** it goes to the stores, and the
  "last updated" date moved.

See `CLAUDE.md` for the working rules.
