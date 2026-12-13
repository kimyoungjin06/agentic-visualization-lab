from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    for width in [1280, 390, 320]:
        page = browser.new_page(viewport={'width':width,'height':900})
        page.set_content((Path(__file__).resolve().parents[1]/'index.html').read_text())
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert page.inner_text('#error')=='0.038 mm'
        page.screenshot(path=f'/tmp/lab{width}.png',full_page=True)
        page.click('#twice')
        assert page.inner_text('#half')=='1.16 s'
        assert page.inner_text('#period')=='0.80 s'
        page.click('#zero')
        assert page.inner_text('#half')=='∞'
        page.press('#freq','End')
        assert page.inner_text('#period')=='0.50 s'
        page.uncheck('#env')
        page.click('#reset')
        assert page.is_checked('#env') and page.inner_text('#half')=='2.31 s'
        with page.expect_download() as d:
            page.click('#csv')
        assert len(d.value.path().read_text().splitlines())==402
        print(width,'OK')
    browser.close()
