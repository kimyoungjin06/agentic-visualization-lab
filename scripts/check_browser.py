"""Exercise the shipped spring page in Chromium, including styles and math."""
import csv
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
import math
from pathlib import Path
import shutil
import statistics

from playwright.sync_api import sync_playwright

PAGE = Path(__file__).resolve().parents[1] / "examples/physics/spring-lab/index.html"


def layout(page, width, url):
    page.set_viewport_size({"width": width, "height": 920})
    page.goto(url)
    for summary in page.locator("summary").all():
        summary.click()
    page.evaluate("document.fonts.ready")
    assert page.evaluate("document.fonts.check('16px Pretendard')")
    assert page.locator(".equation").count() == page.locator(".equation .katex").count() > 0
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), width
    issues = page.locator("button, canvas, #rig, .equation, select").evaluate_all("""
        elements => elements.filter(el => {
          const rect = el.getBoundingClientRect();
          return rect.width && (rect.left < -1 || rect.right > innerWidth + 1 ||
             (el.scrollWidth > el.clientWidth + 1 &&
              !['auto','scroll'].includes(getComputedStyle(el).overflowX)));
        }).map(el => el.id || el.innerText)
    """)
    assert not issues, (width, issues)
    page.tap("#play")
    page.wait_for_function("document.querySelector('#progress').value > 0.15")
    page.press("#play", "Space")
    count = page.inner_text("#count")
    page.wait_for_timeout(180)
    assert count == page.inner_text("#count") and page.is_enabled("#csv")
    page.keyboard.press("Tab")
    assert page.locator("#reset:focus").count() == 1
    page.keyboard.press("Enter")
    assert page.inner_text("#count") == "0개 기록" and page.is_disabled("#csv")
    print(width, "layout, controls OK")


def run(page, preset):
    page.click(f'[data-set="{preset}"]')
    before = page.evaluate("document.querySelector('#position').toDataURL()")
    page.press("#play", "Enter")
    page.wait_for_function("document.querySelector('#progress').value === 8")
    assert page.inner_text("#count") == "401개 기록"
    assert page.evaluate("document.querySelector('#position').toDataURL()") != before
    assert page.evaluate("""() => {
        const c = document.querySelector('#position');
        const data = c.getContext('2d').getImageData(0,0,c.width,c.height).data;
        // Orange sensor points across the entire time axis.
        const bins = new Set();
        for(let i=0;i<data.length;i+=4) {
            if(data[i]>190 && data[i+1]<160 && data[i+2]<80 && data[i+3]>180)
                bins.add(Math.floor((i/4 % c.width)*10/c.width));
        }
        return bins.size>=8;
    }""")
    with page.expect_download() as event:
        page.click("#csv")
    rows = list(csv.reader(event.value.path().read_text().splitlines()))
    assert rows.pop(0) == ["time_s", "position_mm"]
    assert len(rows) == 401
    t, x = zip(*[(float(t), float(x)) for t, x in rows])
    assert list(t) == [i / 50 for i in range(401)]
    assert all(map(math.isfinite, x))
    return x, page.get_attribute("#mass", "transform")


def compare(page):
    base, end = run(page, "base")
    w = math.sqrt(64 - 0.3**2)
    for i, x in enumerate(base):
        t = i / 50
        expected = 8 * math.exp(-0.3*t) * (math.cos(w*t) + 0.3/w*math.sin(w*t))
        assert abs(x-expected) < 1e-8
    drag, _ = run(page, "drag")
    assert page.input_value("#view") == "diff"
    delta = max(abs(x-y) for x, y in zip(base, drag))*1000
    assert 10.82 < delta < 10.86, delta
    noisy, noisy_end = run(page, "noise")
    assert end and end == noisy_end
    sigma = statistics.stdev(x-y for x, y in zip(noisy, base))
    assert 0.03 < sigma < 0.05, sigma
    print("CSV, charts OK", delta, "µm", sigma, "mm")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python optimization to enable assertions")
    handler = partial(SimpleHTTPRequestHandler, directory=str(PAGE.parents[1]))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
        Thread(target=server.serve_forever, daemon=True).start()
        url = f"http://127.0.0.1:{server.server_port}/spring-lab/"
        browser = pw.chromium.launch(executable_path=shutil.which("chromium"))
        page = browser.new_page(has_touch=True)
        page.set_default_timeout(15000)
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.on("requestfailed", lambda req: errors.append(req.url))
        for width in (320, 390, 768, 1024, 1280):
            layout(page, width, url)
        compare(page)
        assert not errors, errors
        browser.close()
        server.shutdown()
