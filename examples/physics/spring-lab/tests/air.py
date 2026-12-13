"""Check the airflow model independently of screen and sampling rates."""
from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
    for width in (1280, 390, 320):
        p = browser.new_page(viewport=dict(width=width, height=930))
        p.set_default_timeout(3500)
        p.set_content((Path(__file__).resolve().parents[1]/"index.html").read_text())
        assert p.is_disabled("#gust")
        p.check("#air")
        p.select_option("#area", ".25")
        p.evaluate("()=>{$('b').value=0;reset()}")
        assert p.evaluate("""()=>trajectory.every((p,i)=>!i||p.e<=trajectory[i-1].e+1e-10)
                            && motion(8).e < linear(8).e""")
        p.select_option("#gust", ".35")
        p.evaluate("()=>{$('b').value=.6;reset()}")
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
        p.screenshot(path=f"/tmp/air{width}.png",full_page=True)
        path = p.evaluate("trajectory.map(p=>p.x)")
        p.select_option("#hz","100")
        p.evaluate("()=>{$('n').value=0;reset()}")
        assert p.evaluate("trajectory.map(p=>p.x)") == path
        p.click("#play")
        assert p.is_disabled("#air")
        p.evaluate("start-=8100")
        p.wait_for_function("state==='done'")
        assert p.evaluate("samples.length===801 && samples.every(([t,x])=>x===motion(t).x)")
        with p.expect_download() as ev:
            p.click("#csv")
        assert len(ev.value.path().read_text().splitlines()) == 802
        p.click("#blind")
        assert p.evaluate("!air && trajectory===null")
        p.click("#free")
        p.evaluate("()=>{$('x').value=0;reset()}")
        assert p.evaluate("motion(1).e>0 && linear(1).e===0")
        print(width,"OK")
        p.close()
