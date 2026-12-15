from playwright.sync_api import sync_playwright
from pathlib import Path
import shutil
import sys
base=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8000/erica/'
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=shutil.which("chromium"),args=['--no-sandbox'])
 c=b.new_context(permissions=['clipboard-write','clipboard-read'])
 p=c.new_page();p.set_default_timeout(5000)
 for width in (1280,320,390,768,1024):
  p.set_viewport_size({'width':width,'height':900})
  for page in ['','design.html','choice1.html','choice2.html','choice3.html']:
   p.goto(base+page,wait_until='domcontentloaded');p.evaluate('document.fonts.ready')
   if not page:
    assert p.locator('details').count()==21
    assert p.locator("#s1233 pre").first.text_content().startswith("목표는")
    assert p.locator("#s1324 pre").first.text_content().startswith("/goal ")
    for name in ("start", "resume", "results"):
     assert p.locator(f'a[href^="{name}.zip?v="]').count()==1
    assert p.locator('#s1324 a[href^="results.zip?v="]').count()==1
    p.locator('.copy').first.click();assert p.evaluate('navigator.clipboard.readText()')==p.locator('pre').first.text_content()
    if width==1280:p.screenshot(path='home.png')
    p.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
   elif 'choice' in page:
    r=p.locator('#rate');assert abs(float(r.input_value())-.30)<.001; assert '2.31' in p.inner_text('body'), page
    if width==1280:p.screenshot(path=page+'.png')
    r.fill('0.6');assert '1.16' in p.inner_text('body')
    p.locator('#reset').click();assert abs(float(r.input_value())-.30)<.001
    if page=='choice1.html' and width==1280:
     with p.expect_download() as info:p.locator('#csv').click()
     info.value.save_as('record.csv');print('CSV lines',len(Path('record.csv').read_text().splitlines()))
   else:
    for i in [1,2,0]:
     p.locator('nav button').nth(i).click();assert p.locator('iframe').get_attribute('src')==f'choice{i+1}.html'
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(page,width)
  print(width,'passed',flush=True)
