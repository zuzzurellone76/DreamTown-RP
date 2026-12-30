from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH'),args=['--no-sandbox'])
    p=b.new_page(viewport={'width':390,'height':844},has_touch=True)
    errors=[]
    p.on('pageerror',lambda e: errors.append(str(e)))
    p.goto((Path(__file__).resolve().parents[1]/'index.html').as_uri())
    ev=p.evaluate
    def tap(name):
        p.get_by_role('button',name=name,exact=True).tap(timeout=10000)
    ev("""localStorage.setItem(petKey,JSON.stringify({version:3,active:petId(0,0),toys:['ball'],animals:[0,5].map((kind,i)=>({kind,name:['Luna','Tito'][i],id:petId(kind,0),variant:0}))}))""")
    p.reload()
    tap('🐶 Animali')
    tap('🌟 Allenamento')
    assert ev("box.scrollWidth<=box.clientWidth&&main.innerText.includes('Cucciolo')")
    assert p.get_by_role('button',name='🏆 Coppa delle zampe · 0/5').is_disabled()
    tap('🐾 Dai la zampa · ☆☆☆')
    tap('Interrompi')
    assert ev('training(activePet()).xp===0')
    for label in ('👋 Saluta','🔄 Girati','🐾 Dai la zampa'):
        tap(label+' · ☆☆☆')
        tap('💕 Fai i complimenti')
    assert ev("training(activePet()).stars.join()==='1,1,1'&&!family[1].training")
    tap('🏆 Coppa delle zampe · 0/5')
    for i in range(5):
        p.wait_for_function(f"main.querySelector('.careNote').textContent.startsWith('Prova {i+1}/')")
        tap(ev("commands(activePet()).find(l=>main.querySelector('.careNote').textContent.includes(l))"))
    tap('Torna agli allenamenti')
    assert ev('activePet().training.best===5&&petAge(activePet())==="Giovane"&&coins===250')
    ev("window.oldRandom=Math.random;Math.random=()=>.1")
    tap('🧠 Ricorda la sequenza · 0/5')
    ev('Math.random=oldRandom')
    tap('🔄 Girati')
    for i in range(5):
        for j in range(i+1):
            p.get_by_role('button',name='👋 Saluta',exact=True).tap(timeout=30000)
    tap('Torna agli allenamenti')
    p.reload()
    assert ev("training(activePet()).memory===5&&training(activePet()).best===5&&ownedToys[0]==='ball'&&training(activePet()).xp===13")
    ev("enterBuilding(0);visitResident(family[1])")
    tap('🌟 Allenamento')
    tap('🐢 Nasconditi nel guscio · ☆☆☆')
    tap('💕 Fai i complimenti')
    assert ev('family[1].training.xp===1&&family[0].training.xp===13')
    ev("activePet().training.xp=23;activePet().training.stars[0]=2;academy(activePet())")
    tap('👋 Saluta · ★★☆')
    tap('💕 Fai i complimenti')
    assert ev("petAge(activePet())==='Adulto'&&activePet().training.stars[0]===3")
    ev("levels(activePet())[1]=10;academy(activePet())")
    tap('👋 Saluta · ★★★')
    assert ev("main.innerText.includes('Ho sete')&&activePet().training.xp===24")
    ev("const invalid=JSON.parse(petSnapshot);invalid.animals[0].training.xp=-1;localStorage.setItem(petKey,JSON.stringify(invalid))")
    p.reload()
    assert ev("!!petWarning&&!family.length")
    assert not errors,errors
    print('PASS PET 4 interruzione, lode, gara, sequenze, villa, livelli, migrazione, dati protetti')
    b.close()
