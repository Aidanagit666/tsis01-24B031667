# Agent instructions

## Scope

Build and maintain a responsive, multilingual personal portfolio website for TSIS #01.

Use the approved requirements in docs/01_requirements.md, content and privacy rules in docs/02_content_privacy.md, and architecture in docs/03_design.md.

The website must use static HTML5, CSS3 and vanilla JavaScript. Do not introduce frameworks, authentication, databases or backend services.

## Commands

Run the website locally:

    python3 -m http.server 8000 --directory src

Open http://localhost:8000 in a browser.

Inspect changes:

    git status
    git diff --check
    git diff

Do not commit, push or deploy without human approval.

## Conventions

- Keep website implementation inside src/.
- Use semantic HTML and accessible native controls.
- Use relative asset paths.
- Use separate CSS and JavaScript files.
- Maintain shared translation keys for kk, ru and en.
- Keep section identifiers stable across languages.
- Preserve the student-approved V4 design: deep navy, ivory, violet and turquoise accents, orbital decorations, original local portraits and translucent cards.
- Use only authorized local photographs.
- Do not invent academic achievements or personal information.
- Do not introduce unnecessary external dependencies.
- Document actual AI suggestions, corrections and verification.
- Never fabricate test results or teacher approval.

## Acceptance criteria

- Implement all requirements and acceptance criteria from docs/requirements.csv.
- Include eight required data-section identifiers: intro, education, subjects, activities, projects, plans, contact and privacy.
- Include language controls with data-testid values lang-kk, lang-ru and lang-en.
- Include data-testid="menu" for the mobile navigation button.
- Update the HTML lang attribute when switching languages.
- Maintain readable English content without JavaScript.
- Support keyboard navigation and visible focus.
- Provide appropriate alt attributes for images.
- Avoid horizontal overflow at 375px.
- Handle unavailable localStorage gracefully.
- Public repository: no secrets or private data.
- Public hosting URLs and external assets must use HTTPS.
- Preserve the student's ability to review and modify all generated code.
- Record actual verification results before marking requirements as passed.
