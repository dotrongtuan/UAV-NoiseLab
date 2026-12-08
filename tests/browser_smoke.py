"""Optional Chromium smoke test. pip install playwright; start npm start before running."""
from pathlib import Path
from tempfile import TemporaryDirectory
import zipfile, wave, io, os, math, struct
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parent.parent
URL=os.environ.get('NOISELAB_URL','http://127.0.0.1:8000')
with TemporaryDirectory() as td, sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox'])
    context=browser.new_context(viewport={'width':1440,'height':1000},accept_downloads=True)
    page=context.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(URL); page.wait_for_function("document.querySelector('#duration').value === '5'")
    if os.getenv('NOISELAB_SCREENSHOTS'): page.screenshot(path=str(ROOT/'docs'/'setup.png'),full_page=True)
    assert page.locator('#overlap').input_value() == '0.75'
    for overlap in ['0.25','0.5','0.875','0.75']:
        page.select_option('#overlap',overlap); assert page.locator('#overlap').input_value()==overlap
    page.click('#reset'); assert page.locator('#overlap').input_value()=='0.75'
    page.select_option('#preset','mission'); assert page.locator('#overlap').input_value()=='0.75'
    page.fill('#duration','1'); page.click('#run'); page.wait_for_function("document.querySelector('#status').textContent.includes('Mô phỏng hoàn tất')")
    assert page.locator('#simKpis').inner_text().find('-10.00')>=0
    if os.getenv('NOISELAB_SCREENSHOTS'): page.screenshot(path=str(ROOT/'docs'/'analysis.png'),full_page=True)
    page.click('[data-page=denoise]'); page.click('#benchmark'); page.wait_for_function("document.querySelectorAll('#benchBody tr').length === 5")
    assert 'NaN' not in page.locator('#benchBody').inner_text()
    if os.getenv('NOISELAB_SCREENSHOTS'): page.screenshot(path=str(ROOT/'docs'/'benchmark.png'),full_page=True)
    page.click('[data-page=export]')
    with page.expect_download() as d: page.click('#exportAll')
    dest=Path(td)/'experiment.zip'; d.value.save_as(str(dest))
    with zipfile.ZipFile(dest) as z:
        assert z.testzip() is None
        assert {'clean.wav','ego.wav','mixture.wav','recovered.wav','benchmark.csv','spectrogram.png','config.json'}<=set(z.namelist())
        with wave.open(io.BytesIO(z.read('mixture.wav'))) as w: assert w.getframerate()==44100 and w.getnframes()==44100
        noise=Path(td)/'noise.wav'; noise.write_bytes(z.read('ego.wav'))
        clean=Path(td)/'clean.wav'; clean.write_bytes(z.read('clean.wav'))
    page.click('[data-page=calibrate]'); page.set_input_files('#measureFile',str(noise)); page.wait_for_function("document.querySelector('#status').textContent.includes('Đã nhập bản ghi hiệu chỉnh')")
    page.click('#calibrateRun'); page.wait_for_function("document.querySelector('#status').textContent.includes('Đã ước lượng PSD')")
    page.click('#validateModel'); page.wait_for_function("document.querySelector('#status').textContent.includes('Đã so sánh PSD')")
    assert 'LSD' in page.locator('#compareInfo').inner_text()
    page.click('#applyProfile'); page.click('[data-page=setup]'); assert page.locator('#noise').input_value()=='measured'
    page.set_input_files('#cleanFile',str(clean)); page.wait_for_function("document.querySelector('#status').textContent.includes('Đã nhập âm thanh sạch')")
    page.click('#run'); page.wait_for_function("document.querySelector('#status').textContent.includes('Mô phỏng hoàn tất')")
    page.click('[data-page=dataset]'); page.fill('#batchCount','2')
    with page.expect_download() as d: page.click('#batchRun')
    dest=Path(td)/'dataset.zip';d.value.save_as(str(dest))
    with zipfile.ZipFile(dest) as z: assert z.testzip() is None and len(z.namelist())==9
    page.click('[data-page=export]');page.click('#localSave');page.click('#localLoad');assert 'Đã mở cấu hình' in page.locator('#status').inner_text()
    page.wait_for_function("navigator.serviceWorker.controller !== null")
    context.set_offline(True);page.reload();page.wait_for_function("document.querySelector('#duration').value === '5'");context.set_offline(False)
    page.set_viewport_size({'width':390,'height':844});page.reload();page.wait_for_function("document.querySelector('#duration').value === '5'")
    assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth + 1')
    if os.getenv('NOISELAB_SCREENSHOTS'):page.screenshot(path=str(ROOT/'docs'/'mobile.png'),full_page=True)
    assert not errors,errors
    browser.close();print('PASS: desktop + mobile layout, simulation, 5 algorithms, ZIP/WAV/PNG, calibration, import, dataset, local project, offline reload.')
