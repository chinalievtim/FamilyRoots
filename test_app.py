"""Optional automated smoke test: pip install playwright; chromium (or use its bundled build)."""
from pathlib import Path
import tempfile, json, os, struct, zlib
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).parent
def png(path):
    def chunk(tag,data):
        return struct.pack('!I',len(data))+tag+data+struct.pack('!I',zlib.crc32(tag+data)&0xffffffff)
    w,h=360,220
    pixels=b''.join(b'\x00'+bytes([102,170,135])*w for _ in range(h))
    path.write_bytes(b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('!2I5B',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(pixels))+chunk(b'IEND',b''))
def main():
 with tempfile.TemporaryDirectory() as td, sync_playwright() as pw:
    temp=Path(td); photo=temp/'fictional-fixture.png'; png(photo)
    exe=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium')
    browser=pw.chromium.launch(headless=True,executable_path=exe if Path(exe).exists() else None,args=['--no-sandbox'])
    context=browser.new_context(viewport={'width':1360,'height':920},accept_downloads=True)
    page=context.new_page(); errors=[]; requests=[]; page.on('pageerror',lambda err:errors.append(str(err)));page.on('request',lambda r:requests.append(r.url));page.on('dialog',lambda dialog:dialog.accept())
    page.goto((ROOT/'FamilyRoots.html').resolve().as_uri());page.wait_for_selector('#content .hero')
    page.screenshot(path=str(ROOT/'preview.png'))
    # Build fictional example and view tree.
    page.locator('[data-action="demo"]').click();expect(page.locator('.stats .value').first).to_have_text('7')
    page.locator('[data-page="tree"]').click();page.wait_for_selector('svg .node');assert page.locator('svg .node').count()==7
    page.screenshot(path=str(ROOT/'tree-preview.png'))
    # Real form, not internal state mutation.
    page.locator('[data-page="people"]').click();page.locator('#topAction').click();page.locator('input[name=name]').fill('Test Ancestor');page.locator('input[name=birth]').fill('1901');page.locator('input[name=death]').fill('1989');page.locator('input[name=place]').fill('Testville');page.locator('textarea[name=bio]').fill('Fictional test data');page.locator('dialog button[type=submit]').click();page.wait_for_selector('dialog',state='hidden');assert page.get_by_text('Test Ancestor',exact=True).count()==1
    # Link creation and cycle rejection.
    page.locator('[data-page="tree"]').click()
    page.locator('#topAction').click(); a=page.locator('select[name=a]'); b=page.locator('select[name=b]'); a.select_option(label='Test Ancestor (1901)'); b.select_option(label='Maya Rivers (1986)');page.locator('dialog button[type=submit]').click();page.wait_for_selector('dialog',state='hidden');assert page.locator('#relList .relationship').count()==10
    page.locator('#topAction').click();a.select_option(label='Maya Rivers (1986)');b.select_option(label='Test Ancestor (1901)');page.locator('dialog button[type=submit]').click();expect(page.locator('#toast')).to_contain_text('замкнутый круг');assert page.locator('#relList .relationship').count()==10;page.locator('#closeDialog').click()
    # Test photo input and tagging.
    page.locator('[data-page="photos"]').click();page.locator('#photoPick').set_input_files(str(photo));page.wait_for_selector('.photo-card');page.locator('.photo-card button.photo-button').click();page.locator('input[name=title]').fill('Fictional photograph');page.locator('input[name=date]').fill('1950');page.locator('dialog label.check').filter(has_text='Test Ancestor').locator('input').check();page.locator('dialog button[type=submit]').click();page.wait_for_selector('dialog',state='hidden');assert page.get_by_text('Fictional photograph',exact=True).count()==1
    page.reload();expect(page.locator('.stats .value').first).to_have_text('8');assert page.locator('.stats .value').nth(1).text_content()=='1'
    # Backup with full original, verify download and data.
    page.locator('[data-page="backup"]').click()
    with page.expect_download() as dl: page.locator('#topAction').click()
    backup=temp/'backup.json';dl.value.save_as(backup);data=json.loads(backup.read_text());assert len(data['people'])==8 and len(data['links'])==10 and len(data['photos'])==1 and data['photos'][0]['data'].startswith('data:image/png;base64,') and len(data['photos'][0]['people'])==1
    # Download GEDCOM for deceased only; actual content.
    page.locator('[data-action="ged-export"]').click()
    with page.expect_download() as dl: page.locator('dialog button[type=submit]').click()
    ged=temp/'tree.ged';dl.value.save_as(ged);assert 'Test Ancestor' in ged.read_text() and 'Maya Rivers' not in ged.read_text()
    # Local relationship matching export and import.
    page.locator('[data-page="matches"]').click();page.locator('[data-action="match-export"]').click();page.locator('input[name=consent]').check()
    with page.expect_download() as dl:page.locator('dialog button[type=submit]').click()
    mf=temp/'matches.json';dl.value.save_as(mf);m=json.loads(mf.read_text());assert any(x['name']=='Test Ancestor' for x in m['people']);assert not any(x['name']=='Maya Rivers' for x in m['people'])
    page.locator('#matchPick').set_input_files(str(mf));page.wait_for_selector('.match');assert page.locator('.match').count()==3
    # Clear and restore via actual UI.
    page.locator('[data-page="backup"]').click();page.locator('[data-action="clear-archive"]').click();expect(page.locator('.stats .value').first).to_have_text('0')
    page.locator('#backupPick').set_input_files(str(backup));expect(page.locator('.stats .value').first).to_have_text('8');assert page.locator('.stats .value').nth(1).text_content()=='1'
    page.locator('#langTop').click();assert page.locator('#pageTitle').text_content()=='Overview'
    page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(ROOT/'mobile-preview.png'))
    assert all(page.locator(sel).bounding_box()['x']+page.locator(sel).bounding_box()['width']<=393 for sel in ['.main','.hero','.stats','aside']), 'Mobile layout overflows'
    assert not errors,errors
    assert not [r for r in requests if r.startswith(('http://','https://'))],requests
    print('PASS: offline file://; IndexedDB persistence; person edit; genealogy; cycle rejection; photo/tag; full backup/restore; GEDCOM; matching; EN/RU; mobile; no HTTP requests; no JS errors.')
    context.close();browser.close()
if __name__=='__main__':main()
