# Ecrã de entrada: formulário limpo à esquerda e, à direita, o caminho do estudante até ao primeiro dia de aulas
R('<a class="brand" href="#entrar"', '<a class="brand" href="/"', count=0)

_PTS = [(58,372),(190,318),(318,232),(430,132),(540,52)]
def _curve(P):
    d = f'M{P[0][0]} {P[0][1]}'
    for i in range(len(P)-1):
        a, b, c, e = P[max(i-1,0)], P[i], P[i+1], P[min(i+2,len(P)-1)]
        d += f' C{b[0]+(c[0]-a[0])/6:.0f} {b[1]+(c[1]-a[1])/6:.0f} {c[0]-(e[0]-b[0])/6:.0f} {c[1]-(e[1]-b[1])/6:.0f} {c[0]} {c[1]}'
    return d
_LB = ['Decidir', 'Documentos', 'Candidatura', 'Visto', 'Primeiro dia de aulas']
_sv = f'<path d="{_curve(_PTS)}" class="r0"/><path d="{_curve(_PTS[:3])}" class="r1"/>'
for i, ((x, y), l) in enumerate(zip(_PTS, _LB)):
    k = 'dn' if i < 2 else 'nw' if i == 2 else 'nx'
    _sv += f'<g class="{k}">'
    if i == 2: _sv += f'<circle class="h" cx="{x}" cy="{y}" r="25"/>'
    _sv += f'<circle class="c" cx="{x}" cy="{y}" r="15"/>'
    if i < 2: _sv += f'<path class="k" d="M{x-5.5} {y+.5}l3.8 3.8 7.4-8"/>'
    if i == 2: _sv += f'<circle class="p" cx="{x}" cy="{y}" r="5"/>'
    _sv += (f'<text x="{x+34}" y="{y-29}" text-anchor="end">{l}</text>' if i == 4 else f'<text x="{x+(30 if i==2 else 22)}" y="{y+27}">{l}</text>') + '</g>'
_route = f'<svg class="lxr" viewBox="20 -6 580 420" fill="none">{_sv}</svg>'

_moon = '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/></svg><svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'
RF('<div class="lhero">', '<form class="lcard" id="loginForm" novalidate>', f'''<div class="lxf">
    <header class="lxt"><a class="lxb" href="/" aria-label="CloseStone, voltar à página inicial"><img src="/logo.webp" alt="" width="38" height="38">CloseStone</a><button type="button" class="ibtn" data-thm aria-label="Mudar entre modo claro e escuro">{_moon}</button></header>
    <div class="lxm">''')
R('''<p class="fine" style="margin-top:6px"><button type="button" class="lnk" data-legal="termos" style="padding:0">Termos</button> · <button type="button" class="lnk" data-legal="privacidade">Privacidade</button> · <button type="button" class="lnk" data-legal="reembolsos">Reembolsos</button></p>
    </form>
  </div>
</section>''', f'''</form></div>
    <footer class="lxe"><a href="/">Voltar ao site</a><span><button type="button" data-legal="termos">Termos</button><button type="button" data-legal="privacidade">Privacidade</button><button type="button" data-legal="reembolsos">Reembolsos</button></span></footer>
  </div>
  <aside class="lxp">
    <div class="lxh"><h1>Do primeiro documento ao primeiro dia de aulas.</h1><p>Aulas curtas por destino, um material pronto a usar em cada passo e um assistente que te ajuda a preparar a candidatura.</p></div>
    <div class="lxv" aria-hidden="true">{_route}<div class="lxc"><small>Próximo passo</small><b>Carta de motivação</b><span>Modelo pronto a editar</span></div></div>
  </aside>
</section>''')
R('<input class="in" id="pass" type="password" autocomplete="current-password" minlength="8">',
  '<div class="lxpw"><input class="in" id="pass" type="password" autocomplete="current-password" minlength="8"><button type="button" id="lgEye" aria-pressed="false">Mostrar</button></div>')
R("document.addEventListener('click',e=>{const b=e.target.closest('[data-lm]');if(b)lgMode(b.dataset.lm)});",
  "function lgHide(){$('pass').type='password';$('lgEye').textContent='Mostrar';$('lgEye').setAttribute('aria-pressed','false')}\n$('lgEye').addEventListener('click',()=>{const s=$('pass').type==='password';if(!s)return lgHide();$('pass').type='text';$('lgEye').textContent='Ocultar';$('lgEye').setAttribute('aria-pressed','true')});\n$('loginForm').addEventListener('submit',lgHide,true);\ndocument.addEventListener('click',e=>{const b=e.target.closest('[data-lm]');if(b){lgHide();lgMode(b.dataset.lm)}});")

_EN = r'''
<style>
html #entrar{min-height:100vh;min-height:100dvh;grid-template-columns:minmax(0,.92fr) minmax(0,1.08fr);background:light-dark(#FFFFFF,#0B1220)}
.lxf{display:flex;flex-direction:column;padding:28px clamp(20px,3.4vw,52px);min-width:0}
.lxt{display:flex;align-items:center;justify-content:space-between}
.lxb{display:inline-flex;align-items:center;gap:11px;font-weight:700;font-size:21px;letter-spacing:-.03em;color:var(--ink);text-decoration:none;border-radius:10px}
.lxb img{width:38px;height:38px}
.lxt .ibtn{border-radius:50%;width:40px;height:40px;background:none;color:var(--ink)}
.lxm{flex:1;display:grid;place-items:center;padding:36px 0}
.lxm .lcard{max-width:410px}
.lxm .lcard h2{font-size:clamp(30px,2.7vw,38px);font-weight:700;letter-spacing:-.035em;line-height:1.08}
.lxm .lcard .sub{font-size:16.5px;margin:10px 0 28px}
.lxm .seg{border-radius:999px;margin-bottom:22px}
.lxm .seg button{border-radius:999px;font-weight:600}
.lxm .seg button[aria-pressed=true]{background:light-dark(#0A2142,#1E3A66);color:#fff;box-shadow:none}
.lxm .in{min-height:52px;font-size:16px;padding:0 16px;background:light-dark(#fff,#0F1828);border:1.5px solid light-dark(#D3DCE8,#33445F)}
.lxm .in:focus{border-color:light-dark(#0A2142,#9DBCE8)}
.lxm .full{min-height:54px;font-size:16.5px;font-weight:700}
.lxpw{position:relative}.lxpw .in{padding-right:92px;width:100%}
.lxpw button{position:absolute;right:6px;top:50%;transform:translateY(-50%);border:0;background:none;color:var(--mute);font-weight:600;font-size:14px;min-height:40px;padding:0 12px;border-radius:9px;cursor:pointer}
.lxpw button:hover{color:var(--ink)}
.lxm .fine{font-size:15px;margin-top:20px}
.lxe{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px 20px;font-size:14px;color:var(--mute)}
.lxe span{display:flex;gap:18px}
.lxe a,.lxe button{color:inherit;text-decoration:none;border:0;background:none;font:inherit;padding:6px 0;cursor:pointer}
.lxe a:hover,.lxe button:hover{color:var(--ink);text-decoration:underline;text-underline-offset:3px}
.lxp{margin:16px 16px 16px 0;border-radius:32px;background:radial-gradient(75% 60% at 88% 4%,#1D4580,transparent 72%),#0A2142;color:#fff;padding:clamp(32px,3.6vw,60px);display:flex;flex-direction:column;gap:20px;min-height:0;overflow:hidden}
.lxh h1{font-size:clamp(34px,3.7vw,60px);font-weight:700;letter-spacing:-.04em;line-height:1.02;max-width:13ch;margin:0;text-wrap:balance}
.lxh p{margin:20px 0 0;font-size:17.5px;line-height:1.55;color:#C9D5E6;max-width:44ch}
.lxv{position:relative;flex:1;min-height:270px;width:100%;max-width:760px;margin:0 auto}
.lxr{position:absolute;inset:0;width:100%;height:100%}
.lxr .r0{stroke:#ffffff40;stroke-width:2.5;stroke-dasharray:2 9;stroke-linecap:round}
.lxr .r1{stroke:#F0921C;stroke-width:3.5;stroke-linecap:round}
.lxr text{fill:#fff;font:600 17px 'Schibsted Grotesk',system-ui,sans-serif;letter-spacing:-.01em}
.lxr .nx text{fill:#B9C7DB}
.lxr .dn .c{fill:#fff}.lxr .k{stroke:#0A2142;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round}
.lxr .nw .c{fill:#F0921C}.lxr .nw .h{fill:#F0921C33}.lxr .nw .p{fill:#0A2142}
.lxr .nx .c{fill:#12305C;stroke:#7F95B5;stroke-width:2}
.lxc{position:absolute;right:0;bottom:3%;background:#fff;color:#0B1B33;border-radius:18px;padding:16px 20px;box-shadow:0 26px 50px -24px #000b;display:grid;gap:2px}
.lxc small{font-size:13px;color:#8A4A00;font-weight:600}.lxc b{font-size:17px;letter-spacing:-.015em}.lxc span{font-size:14px;color:#56657C}
body:has(#entrar:not([style*="none"])) .sheet-p{box-shadow:none!important}
.tabbar:empty,#tabbar:empty{display:none!important}
@media(max-width:1240px){.lxc{display:none}}
@media(max-width:980px){html #entrar{grid-template-columns:1fr}.lxp{display:none}.lxm{place-items:start center;padding:clamp(32px,8vh,72px) 0 36px}.lxf{padding:18px 20px calc(18px + env(safe-area-inset-bottom))}.lxe{justify-content:center;text-align:center;gap:4px 24px}}
@media(min-width:981px) and (max-height:760px){.lxh h1{font-size:clamp(30px,3vw,42px);max-width:18ch}.lxh p{margin-top:12px;font-size:16px}.lxv{min-height:220px}.lxm{padding:20px 0}}
</style>
</head>'''
R('</style>\n</head>', '</style>' + _EN)
