---
id: 5
date: 2026-12-06
tool: Google Gemini
model: not recorded
stage: refactoring
---
## Prompt summary

Final maintainability and refactoring recommendations for V4.

## Exact prompt

Act as a senior frontend software engineer performing a final refactoring review of my TSIS #01 personal portfolio.

The current implementation uses:
- Semantic HTML5.
- A shared CSS stylesheet.
- Vanilla JavaScript.
- Separate translation dictionaries for Kazakh, Russian and English.
- Optional localStorage persistence protected by try/catch.
- Optimized WebP images.
- Accessible navigation and mobile menu.
- Static English fallback without JavaScript.
- Secure external GitHub links.
- No backend, authentication, analytics or external runtime dependencies.

The current V4 visual design is approved and must be preserved.

Review the architecture and suggest five practical refactoring or maintainability improvements.

For every suggestion, provide:
1. Existing implementation.
2. Proposed improvement.
3. Expected benefit.
4. Risk of regression.
5. Priority.
6. Recommended decision: implement now, defer, or reject.
7. Verification procedure.

Do not recommend unnecessary frameworks, backend services or architectural complexity.

Clearly distinguish recommendations from verified findings. Do not claim to have inspected source files that are unavailable to you.

## Complete response

# Final Refactoring Review: TSIS #01 Personal Portfolio

**Role:** Senior Frontend Software Engineer

**Scope:** Static HTML5, shared CSS3, vanilla JavaScript, `kk` / `ru` / `en` dictionaries, `try/catch`-guarded `localStorage`, WebP assets, accessible navigation/mobile menu, static English fallback, `rel="noopener noreferrer"` external GitHub links; zero backend, auth, analytics, or runtime dependencies; V4 visual design preserved.

**Verified vs. Recommendation Boundary:** The bulleted capabilities above are **confirmed project facts** from your description. Source files are not directly inspected here, so the five items below are **architectural recommendations** based on standard vanilla JS/CSS static-site patterns—not claims of observed code defects.

## 1. Key-Parity Guard Between `kk`, `ru`, and `en` Translation Dictionaries

1. **Existing implementation:** Separate translation dictionaries exist for Kazakh (`kk`), Russian (`ru`), and English (`en`), with static English fallback in HTML when JavaScript is disabled.
2. **Proposed improvement:** Add a lightweight build-time or dev-console validation check that compares translation keys across `kk`, `ru`, and `en` against a reference key set, logging any missing or extra keys without altering rendered V4 styles.
3. **Expected benefit:** Prevents silent missing translations or untranslated strings when adding or editing copy in one locale.
4. **Risk of regression:** **Low** if run only in development/CI or behind a manual dev flag; **Low-Medium** if left active in production without care (could emit console messages).
5. **Priority:** High.
6. **Recommended decision:** **Implement now** (as a small dev/validation check, keeping production runtime lean).
7. **Verification procedure:** Temporarily omit a test key in one locale dictionary during local testing, run the key check, confirm the mismatch is reported, and restore the complete dictionary.

## 2. Single Source of Truth for Supported Locale Codes and Fallback Order

1. **Existing implementation:** Localization supports Kazakh, Russian, and English alongside optional `localStorage` persistence and a static English fallback.
2. **Proposed improvement:** Define supported locale identifiers (`"kk"`, `"ru"`, `"en"`), default locale, and fallback order in one centralized constant/helper within your vanilla JS so language switching, `document.documentElement.lang`, and `localStorage` read/write all reference the same list.
3. **Expected benefit:** Eliminates scattered string literals and prevents mismatched locale codes across UI controls, HTML `lang` attributes, and storage keys.
4. **Risk of regression:** **Low**, provided existing `localStorage` keys and locale values stay backward-compatible.
5. **Priority:** Medium-High.
6. **Recommended decision:** **Implement now**.
7. **Verification procedure:** Switch across all three languages, reload with `localStorage` populated and cleared, and verify `document.documentElement.lang`, active UI state, and persisted value match expected codes.

## 3. Section-Scoped CSS Organization with Custom Properties for Spacing and Breakpoints

1. **Existing implementation:** Styling lives in a shared CSS stylesheet supporting semantic HTML5, responsive layout, accessible navigation/mobile menu, and WebP images while preserving the approved V4 look.
2. **Proposed improvement:** Group related rules cleanly by layout, navigation/mobile menu, typography/wrapping, and sections using CSS custom properties for repeated spacing/color/sizing tokens—without changing visual values or class/ID contracts relied upon by JS or accessibility attributes.
3. **Expected benefit:** Makes future edits (such as adjusting mobile text wrapping) easier to locate and safer to maintain in a single stylesheet.
4. **Risk of regression:** **Medium** if cascade order or selector specificity shifts unintentionally during reorganization.
5. **Priority:** Medium.
6. **Recommended decision:** **Defer** (unless you are already modifying a specific section's CSS, where you can tidy just that block).
7. **Verification procedure:** Compare desktop and mobile views (`375px`, `768px`, `1280px`+) before and after refactoring to confirm identical layout geometry, focus rings, and mobile menu behavior.

## 4. Guarded DOM Lookup and Event-Binding Helpers in Vanilla JS

1. **Existing implementation:** Vanilla JavaScript powers interactive behavior, mobile menu accessibility, dictionary swapping, and `try/catch`-protected `localStorage` access without external libraries.
2. **Proposed improvement:** Ensure DOM lookups check for `null` before binding event listeners or updating attributes/text, and keep event handlers modular and idempotent.
3. **Expected benefit:** Prevents `TypeError: Cannot read properties of null` if a shared script runs on a page variant or partial DOM state, keeping mobile menu and language toggles resilient.
4. **Risk of regression:** **Low** when preserving existing element IDs, classes, ARIA attributes, and listener behavior.
5. **Priority:** Medium.
6. **Recommended decision:** **Implement now** (only on interactive bindings that lack explicit null guards).
7. **Verification procedure:** Test navigation links, mobile menu open/close/keyboard dismissal (if used), and language switching in the browser with zero console errors.

## 5. Automated Build Step or Bundler/Minifier Pipeline for Static Assets

1. **Existing implementation:** Plain HTML5, shared CSS, vanilla JS, and pre-optimized WebP images with zero backend or runtime dependencies.
2. **Proposed improvement:** Introduce a Node/bundler build pipeline to transpile, bundle, or minify HTML/CSS/JS assets automatically.
3. **Expected benefit:** Potential minor byte savings on text assets.
4. **Risk of regression:** **Medium-High** for a small static portfolio—adds tooling overhead, build-artifact drift risk, and potential edge-case minification surprises for minimal gain when images are already WebP and Lighthouse performance is already high (`99`).
5. **Priority:** Low.
6. **Recommended decision:** **Reject** for this scope (keeps the repository simple, transparent, and true to zero-dependency static HTML/CSS/JS).
7. **Verification procedure:** N/A (rejected); continue serving clean, well-formatted static HTML5, CSS3, vanilla JS, and WebP assets directly.

## Follow-Up Options

## Output used

Accept dictionary parity validation already reported in the test evidence. Reject a bundler. Defer structural refactors.

## Problems found

No source inspection by Gemini. A missing-key negative test and persistent CI guard are not established.

## Changes made

No new refactoring code implemented during this exchange.

## Verification sources

`docs/evidence/testing/storage-simulation.txt`; `src/js/main.js`; `src/js/translations.js`; `docs/05_ai_review.md`.
