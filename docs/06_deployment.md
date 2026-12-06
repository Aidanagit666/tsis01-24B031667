# Deployment and launch

## Hosting platforms (all must use HTTPS)

InfinityFree hosts the static HTML/CSS/JS website; GitHub stores the versioned source. The student created a free hosting account, zipped `index.html`, `css`, `js` and `assets` from `src/`, and used Upload & Unzip in `/htdocs`. Documentation, AI records and submission files are not part of the website deployment.

## Public URL

https://aidana-portfolio.infinityfree.me/

## Release tag

Planned `v1.0`; not yet created at the time of this record. Website implementation commit: `145d84e`.

## Launch date

2026-12-06 (student browser evidence at 19:34–19:35, UTC+5).

## Screenshots

- [Hosting directory](evidence/deployment/hosting-htdocs.png)
- [HTTPS website](evidence/deployment/hosted-https.png)
- [EN](evidence/deployment/hosted-en.png), [RU](evidence/deployment/hosted-ru.png), [KK](evidence/deployment/hosted-kk.png)
- [Mobile](evidence/deployment/hosted-mobile-en.png), [menu](evidence/deployment/hosted-mobile-menu.png)
- [Hosted Lighthouse](evidence/testing/lighthouse-hosted.png)

## Checks on hosted site

Student reported 8/8 PASS: three languages, photos, five project links, mobile 375 px layout, mobile menu and section navigation. Independent visitor reported successful navigation, language switching, links and mobile usability. Hosted Lighthouse: 99 / 100 / 96 / 100. No test credentials are required.

## Hosting limitations

Lighthouse observed a query-parameter redirect (`i=1` to `i=2`); exact cause not verified. A free host may impose availability and resource limits. The Kazakh About heading wraps mid-word at the observed viewport. The original default `index2.html` was still present in the directory screenshot; the actual index.html loaded correctly. Final tag and source-to-host consistency must be checked before submission.
