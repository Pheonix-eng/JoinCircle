"""Run with Python and Playwright, from any directory."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
sizes = {1348:(850,'desktop'), 768:(1024,'tablet'), 390:(844,'mobile')}
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    print(browser.version)
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto((root/'dist/index.html').as_uri())
    page.evaluate('document.fonts.ready')
    assert page.evaluate('Array.from(document.images).every(i=>i.naturalWidth>0)')
    for w in [320,360,375,390,414,576,768,820,991,992,1024,1199,1200,1348,1440,1920]:
        h,name = sizes.get(w,(900,None))
        page.set_viewport_size({'width':w,'height':h})
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"),w
        assert page.locator('#links').is_visible() == (w>=992)
        if name:
            print(name,page.evaluate("Array.from(document.querySelectorAll('h1,form,.stats,h2,footer')).map(e=>Math.round(e.getBoundingClientRect().top))"))
            page.screenshot(path=root/'docs'/f'developed-{name}.png',full_page=True)
        if w<992:
            page.click('#toggle')
            assert page.is_visible('#links')
            page.keyboard.press('Escape')
            assert not page.is_visible('#links')
            assert page.evaluate("document.activeElement.id==='toggle'")
            page.click('#toggle')
            page.mouse.click(10,h-15)
            assert not page.is_visible('#links')
    assert page.evaluate("Array.from(document.links).every(a=>a.hash ? document.querySelector(a.hash) : a.origin==='https://www.joincircle.ca')")
    assert page.locator('.categories a').count()==3
    page.route('https://www.joincircle.ca/**',lambda r:r.fulfill(body='Test destination'))
    page.fill('input','board games')
    page.select_option('select','friends')
    page.click('form button')
    assert page.url=='https://www.joincircle.ca/events.php?q=board+games&category=friends'
    assert not errors,errors
    print('Passed layout, assets, links, navigation and search')
    browser.close()
