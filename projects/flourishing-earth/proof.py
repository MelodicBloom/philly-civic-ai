from pathlib import Path
from playwright.sync_api import sync_playwright, expect
from urllib.parse import quote
import hashlib,tempfile,json,io,csv,re,sys
from functools import partial
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
p=Path(__file__).resolve().parent
candidate='--candidate' in sys.argv
src=p/('candidate/flourishing-earth-candidate.html' if candidate else 'source/portable(1).html')
evidence=p/('candidate-evidence' if candidate else 'evidence')
raw=src.read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert hashlib.sha256((p/'source/portable(1).html').read_bytes()).hexdigest()=='32cd0916c65afd56b9ef1b0e5c2e80175140049b084a68d976facdb4740503d5'
rows=[]
for x in re.findall(r"^  \{ id: .*?mapY: \d+ \},",raw.decode(),re.M):
 obj=re.search(r'\{ (.*) \}',x).group(1)
 rows.append({})
 rows[-1]={k:(s or n) for k,s,n in re.findall(r"(\w+):\s*(?:'([^']*)'|(-?[0-9.]+))",obj)}
assert len(rows)==4
def run(pw,browser):
 out={}
 with tempfile.TemporaryDirectory() as d:
  a=Path(d)/src.name;a.write_bytes(raw)
  bad=Path(d)/'invalid-dataset.html';assert raw.count(b'health: 42,')==1
  bad.write_bytes(raw.replace(b'health: 42,',b'health: 999,'))
  server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=d))
  Thread(target=server.serve_forever,daemon=True).start()
  base='http://127.0.0.1:'+str(server.server_port)+'/'
  for name, viewport, touch in [('desktop',{'width':1440,'height':1000},False),('mobile',{'width':390,'height':844},True)]:
   c=browser.new_context(viewport=viewport,has_touch=touch,reduced_motion='reduce',accept_downloads=True)
   blocked=[]; c.route('**/*',lambda r:r.continue_() if r.request.url.startswith(base) else (blocked.append(r.request.url),r.abort()))
   page=c.new_page(); errs=[];page.on('pageerror',lambda x:errs.append(str(x)))
   page.goto(base+quote(a.name)); expect(page.locator('#trend-chart svg')).to_be_visible()
   expect(page.locator('#trend-chart svg circle title')).to_have_count(12)
   temp=page.locator('#trend-chart svg circle title').all_text_contents()
   selector=page.locator('[data-metric=anomaly]'); selector.focus();page.keyboard.press('Enter')
   expect(selector).to_have_attribute('aria-pressed','true')
   anomalies=page.locator('#trend-chart svg circle title').all_text_contents();assert temp!=anomalies
   table=page.locator('[data-action=table]');table.focus();page.keyboard.press('Space')
   expect(page.get_by_role('table',name='Original prototype monthly example data')).to_be_visible()
   fieldrows=page.locator('.chart-panel tbody tr').all_inner_texts()
   assert len(fieldrows)==12 and all(float(r.split('\t')[-1])==float(anomalies[i].split(': ')[1].split()[0]) for i,r in enumerate(fieldrows))
   page.locator('.chart-panel').screenshot(path=evidence/f'{name}-chart.png')
   button=page.locator('[data-action=source]').filter(visible=True).first
   label=button.get_attribute('aria-label') or button.inner_text();button.focus();page.keyboard.press('Enter')
   dialog=page.get_by_role('dialog');expect(dialog).to_be_focused()
   expect(dialog).to_contain_text('Flourishing_earth_dashboard_part_1.txt')
   focus=[]
   for i in range(5):
    page.keyboard.press('Tab');focus.append(page.evaluate('!!document.activeElement.closest("[role=dialog]")'))
   page.keyboard.press('Shift+Tab'); backwards=page.evaluate('!!document.activeElement.closest("[role=dialog]")')
   page.screenshot(path=evidence/f'{name}-source.png')
   page.keyboard.press('Escape');expect(dialog).to_have_count(0)
   focus_return=button.evaluate('el=>el===document.activeElement')
   exp=page.get_by_role('button',name='Export example records');exp.focus()
   with page.expect_download() as dl: page.keyboard.press('Enter')
   got=dl.value
   content=got.path().read_bytes()
   metadata,data=content.decode().split('\r\n',1)
   records=list(csv.DictReader(io.StringIO(data)))
   assert 'status=demonstration' in metadata and 'observation_date=unspecified' in metadata and 'science_verified=false' in metadata
   assert rows and records==[{k:r[k] for k in records[0]} for r in rows]
   (evidence/f'{name}-records.csv').write_bytes(content)
   overflow=page.evaluate('document.documentElement.scrollWidth-innerWidth');assert overflow<=0
   assert not errs, errs
   page.goto(base+bad.name+'#research'); expect(page.locator('main')).to_contain_text('Errors detected')
   visible_failure=page.locator('main').get_by_text('Errors detected',exact=True).count()>0
   badexport=page.locator('[data-action=download-regions]').filter(visible=True).first
   export_rejected=not (badexport.count() and badexport.is_enabled())
   includes_bad=None
   if not export_rejected:
    with page.expect_download() as bdl: badexport.click()
    includes_bad=b'"999"' in bdl.value.path().read_bytes()
   page.screenshot(path=evidence/f'{name}-invalid.png')
   out[name]=dict(viewport=viewport,chart_temperature_points=len(temp),matching_chart_anomaly_table_rows=len(fieldrows),drawer_focus_on_open=True,drawer_tab_containment=all(focus),drawer_shift_tab_inside=backwards,drawer_focus_return=focus_return,drawer_escape=True,region_export_rows=len(records),csv_filename=got.suggested_filename,csv_sha256=hashlib.sha256(content).hexdigest(),horizontal_overflow_pixels=overflow,errors=errs,invalid_reports_problem=visible_failure,invalid_export_rejected=export_rejected,invalid_csv_contains_999=includes_bad,blocked_external_requests=len(blocked),source_button=label)
   if candidate: assert all(focus) and backwards and focus_return and export_rejected and visible_failure
   c.close()
  server.shutdown()
 return out
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu'])
 v=browser.version
 out=run(pw,browser)
 browser.close()
assert src.read_bytes()==raw
(evidence/'receipt.json').write_text(json.dumps(dict(source_sha256=sha,source_bytes=len(raw),source_untouched=True,candidate=candidate,browser=v,software_rendering=True,results=out),indent=2)+'\n')
