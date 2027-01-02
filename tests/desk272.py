"""DT-041 · Dialogo al banco E3."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=browser.new_page(viewport={'width':320,'height':568},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    p.set_default_timeout(30000)
    ev("profile.name='Blu';closeBox();enterBuilding(22);x=245;y=200")
    def talk(t):
        p.locator("form input").fill(t)
        p.locator("form button").tap()
        return p.locator(".log").inner_text().splitlines()[-1]
    p.get_by_role('button',name='💬 Chat').tap()
    assert 'Giada' in p.locator('h2').inner_text()
    assert 'Torta di mele' in talk('Vorrei iscrivermi')
    assert '10 monete' in talk('Quanto costa?')
    assert 'confermo' in talk('La torta di mele')
    assert 'nessuna modifica' in talk('No grazie')
    talk('sì')
    assert ev('coins===200&&!profile.course')
    talk('Vorrei iscrivermi al frullato')
    assert 'aula' in talk('Sì, confermo!')
    talk('Confermo')
    assert ev('coins===190&&profile.course.id===1')
    assert 'scale' in talk('Dove devo andare?')
    talk('Cambia corso')
    talk('confermo')
    assert 'gratis' in talk('Frullato di fragole')
    talk('sì')
    assert ev('coins===190&&profile.course.id===1')
    assert 'dati personali' in talk('Numero di telefono?')
    ev("closeBox();x=270;y=420;chat()")
    assert 'Giada' not in p.locator('h2').inner_text()
    ev('closeBox();x=270;y=210;coins=2;delete profile.course;chat()')
    assert 'mancano 8' in talk('Crema di pomodoro')
    assert ev('coins===2&&!profile.course')
    assert not errors,errors
    print('PASS chat E3')
    browser.close()
