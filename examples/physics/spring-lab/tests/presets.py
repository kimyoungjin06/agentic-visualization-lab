from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright

with sync_playwright() as w:
    b = w.chromium.launch(executable_path=shutil.which('chromium'))
    for width in (320, 390, 1280):
        p = b.new_page(viewport=dict(width=width, height=920))
        p.set_default_timeout(3000)
        p.set_content((Path(__file__).resolve().parents[1]/'index.html').read_text())
        assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
        for key, test in [('base','k===64 && b===.6 && !air && sigma===0 && hz===50'),
                          ('drag',"air && peak>10 && peak<12 && $('view').value==='diff'"),
                          ('noise','!air && sigma===.04'), ('unknown','blind'), ('base','!blind && k===64 && !air && sigma===0')]:
            p.click('[data-set="'+key+'"]')
            assert p.evaluate(test), (width, key)
        p.evaluate("()=>{elapsed=8;record();change('done')}")
        assert p.evaluate('samples.length===401')
        p.close()
    b.close()
