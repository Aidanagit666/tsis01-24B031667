# TSIS #01 personal website

## Student

Information Systems, third year, KBTU. Required administrative details are recorded in the course submission metadata.

## Links

- Repository: current course repository.
- Hosted website and AI project URL: pending confirmation for final submission.
- Planned release: `v1.0` (not yet tagged).

## Scope

Original static trilingual portfolio (KK/RU/EN), covering introduction, education, subjects, activities, projects, plans, contact and privacy. Built with HTML5, CSS3 and vanilla JavaScript. No backend, accounts, analytics or runtime package dependencies.

## How to run

From the repository root:

```sh
python3 -m http.server 8000 --directory src
```

Open `http://localhost:8000`. Stop the server with Ctrl+C. The local HTTP address is for development only; public deployment must use HTTPS.

## Repository map

| Path | Purpose |
|---|---|
| `src/` | Website source and local assets |
| `docs/` | Requirements, privacy, design, testing, review, deployment and reflection |
| `docs/diagrams/` | Editable diagrams and wireframes |
| `docs/evidence/` | Development and verification evidence |
| `ai/` | Actual AI exchanges |
| `submission/` | Final submission artifacts |
| `AGENTS.md` | Agent instructions |
| `LICENSES.md` | Sources and asset permissions |
| `submission.json` | Course submission metadata |

## Verification status

V4 visual review and language switching were reported successful by the student. Project links were reported working. Exact 375 CSS pixel overflow, keyboard navigation, fallback behavior, security, performance and hosted checks are not yet fully verified. See `docs/tests.csv` and `docs/04_testing.md` for executed results when recorded. Public photo distribution permission must be confirmed before release.

Never commit passwords, tokens, private data or unauthorized images.
