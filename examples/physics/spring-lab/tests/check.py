from pathlib import Path
import shutil
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=shutil.which('chromium'))
    for width in (1280,390,320):
        p=browser.new_page(viewport=dict(width=width,height=920),has_touch=True)
        p.set_default_timeout(3000)
        p.on('pageerror',lambda e:print(e))
        p.set_content((Path(__file__).resolve().parents[1]/'index.html').read_text())
        p.screenshot(path=f'/tmp/spring{width}.png',full_page=True)
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        box=p.locator('#mass').bounding_box()
        px,py=box['x']+30,box['y']+15
        p.mouse.move(px,py)
        p.mouse.down()
        p.mouse.move(px,py-35,steps=6)
        p.mouse.up()
        p.wait_for_function('samples.length>5')
        p.click('#play')
        assert p.evaluate("x0<8 && state==='paused'")
        p.click('#reset')
        if width!=1280:
            p.tap('#blind')
            p.tap('#play')
            p.wait_for_function('samples.length>5')
            p.tap('#reset')
            continue
        for b in [0,2,16,30,40]:
            p.evaluate("val=>{ $('k').value=64;$('b').value=val;reset() }",b)
            assert p.evaluate("""()=>{
                let prev=motion(0);
                for(let i=1;i<800;i++){
                    let y=motion(i/100);
                    if(!Number.isFinite(y.e)||y.e>prev.e+1e-10)return false;
                    if(b>=16&&y.x<0)return false;
                    if(!b&&Math.abs(y.e-prev.e)>1e-10)return false;
                    prev=y;
                }
                return true
            }""")
        p.evaluate("()=>{ $('k').value=60;$('b').value=.6;$('x').value=8;reset() }")
        p.select_option('#unit','ms')
        p.click('#play')
        for view in ('a','e','phase'):
            p.select_option('#view',view)
        p.wait_for_function('elapsed>2')
        p.screenshot(path='/tmp/moving.png')
        p.wait_for_function("state==='done'",timeout=11000)
        with p.expect_download() as ev:
            p.click('#csv')
        file=ev.value.path()
        assert len(file.read_text().splitlines())==402
        assert file.read_text().startswith('time_ms,position_mm\n0,')
        shutil.copy(file,'/tmp/spring-test.csv')
        p.click('#blind')
        assert not p.is_visible('#k') and not p.is_visible('#b')
        p.click('#play')
        p.evaluate('start-=8100')
        p.click('#reveal')
        assert 'N/m' in p.inner_text('#answer')
    print('OK')
