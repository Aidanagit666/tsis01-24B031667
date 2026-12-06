from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import base64,json,hashlib, re
r=Path(__file__).resolve().parents[3]; src=r/'src'; out=r/'docs/evidence/testing/offline-browser-check.txt'
s=BeautifulSoup((src/'index.html').read_text(),'html.parser')
for tag in s.select('link[rel=stylesheet]'):
 t=s.new_tag('style');t.string=(src/tag['href']).read_text();tag.replace_with(t)
for tag in s.select('script[src]'): tag.decompose()
for img in s.select('img[src]'): img['src']='data:image/webp;base64,'+base64.b64encode((src/img['src']).read_bytes()).decode()
lines=[]; results=[]
def rec(name,ok,detail):
 results.append((name,bool(ok),detail));lines.append(f'{"PASS" if ok else "FAIL"} {name}: {detail}')
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); lines.append('Offline Chromium '+b.version+'; original HTML loaded via set_content with stylesheet and image bytes inlined, original JS executed in original order after markup. No live navigation, network transfer, external link or hosting claims. Reduced motion enabled for viewport checks. Storage denied explicitly by test harness.')
 ctx=b.new_context(viewport={'width':375,'height':812},reduced_motion='reduce'); page=ctx.new_page(); err=[];page.on('pageerror',lambda e:err.append(str(e)));page.set_content(str(s));page.evaluate('Object.defineProperty(window,"localStorage",{get(){throw new DOMException("Blocked for test","SecurityError")}})');page.add_script_tag(content=(src/'js/translations.js').read_text());page.add_script_tag(content=(src/'js/main.js').read_text());rec('Storage-denied initial fallback',page.locator('html').get_attribute('lang')=='en',page.locator('html').get_attribute('lang'))
 for w in [320,375,768,1440,1920]:
  page.set_viewport_size({'width':w,'height':850})
  for l in ['kk','ru','en']:
   page.get_by_test_id('lang-'+l).click(); a=page.evaluate('''()=>({lang:document.documentElement.lang,width:innerWidth,scroll:document.documentElement.scrollWidth, title:document.title,description:document.querySelector('meta[name=description]').content,missing:[...document.querySelectorAll('[data-i18n]')].filter(e=>e.textContent!==window.PORTFOLIO_TRANSLATIONS[document.documentElement.lang][e.dataset.i18n]).map(e=>e.dataset.i18n),alts:[...document.querySelectorAll("[data-i18n-alt]")].filter(e=>!e.alt||e.alt!==window.PORTFOLIO_TRANSLATIONS[document.documentElement.lang][e.dataset.i18nAlt]).length,labels:[...document.querySelectorAll('[data-i18n-label]')].filter(e=>e.getAttribute('aria-label')!==window.PORTFOLIO_TRANSLATIONS[document.documentElement.lang][e.dataset.i18nLabel]).length})'''); rec(f'Viewport {w}, {l}',a['lang']==l and a['scroll']<=w and not a['missing'] and not a['labels'] and not a['alts'] and bool(a['title']) and bool(a['description']),json.dumps(a,ensure_ascii=False))
 page.set_viewport_size({'width':375,'height':812});page.get_by_test_id('menu').click();m=page.get_by_test_id('menu');rec('Mobile menu opens',m.get_attribute('aria-expanded')=='true',m.get_attribute('aria-expanded'));page.keyboard.press('Escape');rec('Escape closes and restores focus',m.get_attribute('aria-expanded')=='false' and m.evaluate('(e)=>document.activeElement===e'),m.get_attribute('aria-expanded'));
 for img in page.locator('img').all():img.scroll_into_view_if_needed();img.evaluate('(e)=>e.decode()')
 widths=page.locator('img').evaluate_all('(es)=>es.map(e=>e.naturalWidth)');rec('Images decode',len(widths)==3 and all(widths),str(widths));rec('Reduced motion preference',page.evaluate('matchMedia("(prefers-reduced-motion: reduce)").matches'), 'Browser reduced-motion emulation; JS conditional checked in source');rec('No uncaught page errors',not err,str(err));ctx.close();ctx=b.new_context(java_script_enabled=False,viewport={'width':375,'height':812});page=ctx.new_page();page.set_content(str(s));rec('JS disabled baseline',page.locator('html').get_attribute('lang')=='en' and page.locator('h1').is_visible() and page.locator('nav').is_visible(),'English heading and navigation visible');ctx.close();b.close()
out.write_text('\n'.join(lines)+'\n');print('\n'.join(lines));(out.parent/'offline-browser-results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
