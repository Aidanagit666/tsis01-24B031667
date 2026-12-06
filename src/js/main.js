'use strict';
(() => {
  const root = document.documentElement;
  const dictionaries = window.PORTFOLIO_TRANSLATIONS;
  if (!dictionaries) return;
  const buttons = [...document.querySelectorAll('[data-lang]')];
  const menu = document.querySelector('[data-testid="menu"]');
  const nav = document.querySelector('#navigation');
  const storageKey = 'portfolio-language';
  const valid = lang => Object.hasOwn(dictionaries, lang);
  function setLanguage(lang) {
    if (!valid(lang)) lang = 'en';
    document.querySelectorAll('[data-i18n]').forEach(node => {
      const value = dictionaries[lang][node.dataset.i18n];
      if (typeof value === 'string') node.textContent = value;
    });
    document.querySelectorAll('[data-i18n-alt]').forEach(node => {
      const value = dictionaries[lang][node.dataset.i18nAlt];
      if (typeof value === 'string') node.alt = value;
    });
    root.lang = lang;
    document.title = dictionaries[lang].pageTitle;
    document.querySelector('meta[name="description"]').content = dictionaries[lang].metaDescription;
    document.querySelectorAll("[data-i18n-label]").forEach(node => node.setAttribute("aria-label", dictionaries[lang][node.dataset.i18nLabel]));
    buttons.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.lang === lang)));
  }
  let preferred = 'en';
  try { preferred = localStorage.getItem(storageKey) || 'en'; } catch (_) { /* storage optional */ }
  setLanguage(preferred);
  buttons.forEach(button => button.addEventListener('click', () => {
    setLanguage(button.dataset.lang);
    try { localStorage.setItem(storageKey, button.dataset.lang); } catch (_) { /* storage optional */ }
  }));
  function closeMenu(restoreFocus = false) {
    nav.classList.remove('open');
    menu.setAttribute('aria-expanded', 'false');
    if (restoreFocus) menu.focus();
  }
  menu.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    menu.setAttribute('aria-expanded', String(open));
    if (open) nav.querySelector('a').focus();
  });
  nav.addEventListener('click', event => { if (event.target.closest('a')) { closeMenu(); const target = document.querySelector(event.target.closest('a').hash); if (target) { target.tabIndex = -1; target.focus({preventScroll:true}); } } });
  document.addEventListener('keydown', event => { if (event.key === 'Escape' && nav.classList.contains('open')) closeMenu(true); });
  root.classList.add('js');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const observer = new IntersectionObserver(entries => entries.forEach(entry => {
      if (entry.isIntersecting) { entry.target.classList.add('reveal'); observer.unobserve(entry.target); }
    }), { threshold: 0.12 });
    document.querySelectorAll('.section').forEach(section => observer.observe(section));
  }
})();
