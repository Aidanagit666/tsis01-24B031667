# TSIS #01 personal website

## Student

Information Systems, third year, KBTU. Required administrative details are recorded in the course submission metadata.

## Links

- Repository: https://github.com/Aidanagit666/tsis01-24B031667
- Hosted website: https://aidana-portfolio.infinityfree.me/
- Vibe coding: ChatGPT; Gemini supplemental review. Platform: https://chatgpt.com/. Project share URL: https://chatgpt.com/share/6b158263-7bb8-83ed-9148-2a3048023beb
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

V4 is deployed. Student reported 8/8 hosted manual checks; independent visitor reported no critical issues. Local and hosted Lighthouse performance both 99. See `docs/tests.csv` and `docs/04_testing.md` for scoped results, including the corrected offline browser candidate. Upload the updated src files before tagging. Photo provenance is documented in LICENSES.md.

Never commit passwords, tokens, private data or unauthorized images.
