# Área do aluno: Início centrado no próximo passo e no caminho; aulas mais fáceis de navegar
NEW_PAINEL = r'''function vPainel(){const s=stats(),cp=cand(),na=nextAction();const p=S.prof;
return`<div class="hi"><h1>${greet()}, ${esc(first())}</h1><p>${S.plan?esc(S.plan)+(S.exp?' · acesso até '+dd(S.exp):''):'Ainda sem plano'} · <button type="button" class="lnk" data-prof>${esc(p.level)} em ${esc(p.dest)}</button></p>${demoSel()}</div>
${banners()}
<section class="nx ${na.tone||''}" aria-label="Próximo passo"><div class="nxb"><span class="nxk">${na.k}</span><h2>${esc(na.t)}</h2>${na.d?`<p>${esc(na.d)}</p>`:''}${na.pc!=null?`<div class="nxp"><div class="bar or"><i style="width:${na.pc}%"></i></div><span class="num">${na.pc}%</span></div>`:''}</div><button type="button" class="btn or nxg" ${na.a}>${na.ic?ic(na.ic,17):''}${esc(na.b)}</button></section>
${caminho()}
<div class="trio">
 <button type="button" class="tri" data-st="aulas"><span class="sm muted">Aulas</span><b class="num">${s.d}<small>/${s.t}</small></b><div class="bar"><i style="width:${s.p}%"></i></div></button>
 <button type="button" class="tri" data-st="${hasAgent()?'dossie':'planos'}"><span class="sm muted">Candidatura</span><b class="num">${hasAgent()?cp+'%':'—'}</b>${hasAgent()?`<div class="bar or"><i style="width:${cp}%"></i></div>`:'<span class="sm muted">no Dossiê Pronto</span>'}</button>
 <button type="button" class="tri" data-st="aulas"><span class="sm muted">Esta semana</span><b class="num">${streakDays()}<small> ${streakDays()===1?'dia':'dias'}</small></b><span class="wk2">${weekOn().map((o,i)=>`<i class="${o?'on':''}" title="${['seg','ter','qua','qui','sex','sáb','dom'][i]}"></i>`).join('')}</span></button>
</div>`}
'''
RF('function vPainel(){', '\nfunction vAulas(){', NEW_PAINEL)

HELPERS = r'''
/* ---------- Início: próximo passo e caminho ---------- */
function nextAction(){
 if(!S.plan)return{k:'Para começar',t:'Escolhe o teu plano',d:'As aulas, os materiais e a comunidade abrem assim que o pagamento for confirmado.',b:'Ver planos',a:'data-st="planos"',ic:'card'};
 const fx=S.docs.find(d=>d.st==='fix');if(fx&&hasAgent())return{k:'A equipa pediu uma correção',t:fx.name,d:fx.note||'Abre o Dossiê para ver o que falta.',b:'Corrigir documento',a:'data-st="dossie"',ic:'up',tone:'warn'};
 const n=stats().next;if(n){const ls=modLes(n.m),d=ls.filter(l=>S.done.includes(l[0])).length;return{k:S.done.length?'Continua onde paraste':'A tua primeira aula',t:n.l[1],d:n.m.name+' · aula '+(ls.findIndex(l=>l[0]===n.l[0])+1)+' de '+ls.length+' · '+n.l[2]+' min',pc:Math.round(d/ls.length*100),b:S.done.length?'Continuar':'Começar aula',a:`data-les="${esc(n.l[0])}"`,ic:'play'}}
 const miss=S.docs.find(d=>d.st==='none');if(miss&&hasAgent())return{k:'Próximo documento',t:miss.name,d:'Carrega-o no Dossiê para a pré-verificação.',b:'Carregar',a:'data-st="dossie"',ic:'up'};
 return{k:'Tudo em dia',t:'Concluíste as aulas do teu plano',d:'Revê os materiais ou fala com a comunidade.',b:'Ver materiais',a:'data-st="materiais"',ic:'file'}}
const STAR='<svg viewBox="0 0 40 40" width="18" height="18" aria-hidden="true"><path d="M20 4l3.4 12.6L36 20l-12.6 3.4L20 36l-3.4-12.6L4 20l12.6-3.4z" fill="currentColor"/></svg>';
function caminho(){const p=S.prof,d=DS[p.dest];
 const st=d?[['Planear',['M0','M1'],'O que estudar, onde e quanto custa'],['Documentos',['M2'],'Pedir, legalizar e traduzir'],['Candidatura',[d],'O processo em '+p.dest],['Resposta',null,'Admissão e matrícula','c3'],['Chegada',null,'Primeiros passos no país']]
  :[['Planear',['M0','M1'],'O que estudar, onde e quanto custa'],['Documentos',['M2'],'Pedir, legalizar e traduzir'],['Candidatura',[LV[p.level]||'M3'],p.level+' em Portugal'],['Resposta',null,'Admissão, caução e matrícula','c3'],['Visto',['M5'],'Pedido, VFS e viagem'],['Chegada',['VP'],'Casa, AIMA, NIF e trabalho']];
 let cur=-1;const rows=st.map(([n,ids,sub,ck],i)=>{const ms=(ids||[]).map(id=>MODS.find(m=>m.id===id)).filter(Boolean);const ls=ms.flatMap(m=>modLes(m).map(l=>({l,m})));const pc=ls.length?Math.round(ls.filter(x=>S.done.includes(x.l[0])).length/ls.length*100):(ck&&S.chk[ck]==='ok'?100:0);const done=pc>=100;if(!done&&cur<0)cur=i;return{n,sub,ms,ls,pc,done,ck}});
 if(S.rOpen==null)S.rOpen=cur;
 return`<section class="card route" aria-label="O teu caminho"><div class="ch"><h2>O teu caminho</h2><span class="sm muted">${esc(p.level)} em ${esc(p.dest)} · início ${esc(p.start)}</span></div><ol class="rt">${rows.map((r,i)=>{const lock=r.ms.length&&!r.ms.every(m=>unlocked(m));const open=S.rOpen===i;const state=r.done?'done':i===cur?'cur':'next';
 return`<li class="rs ${state}${open?' open':''}"><button type="button" class="rh" data-rs="${i}" aria-expanded="${open}"><span class="node">${r.done?ic('check',15):i===cur?STAR:i+1}</span><span class="rn"><b>${esc(r.n)}</b><span class="sm muted">${r.done?'Concluído':i===cur?(r.pc?'A decorrer · '+r.pc+'%':'Estás aqui'):esc(r.sub)}</span></span>${r.ls.length?`<span class="rp num">${lock?ic('lock',15):r.pc+'%'}</span>`:''}<svg class="chev" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg></button>
 <div class="rb">${lock?`<div class="rlock">${ic('lock',16)}<span>Esta etapa abre com o plano ${esc(PLANS[Math.min(...r.ms.map(m=>m.min))]||'Dossiê Pronto')}.</span><button type="button" class="btn or sm" data-st="planos">Ver planos</button></div>`:''}${r.ls.length?`<div class="rl">${r.ls.map(x=>{const dn=S.done.includes(x.l[0]);const nxt=!dn&&r.ls.find(y=>!S.done.includes(y.l[0]))===x;return`<button type="button" class="rli${dn?' ok':''}${nxt?' nx2':''}" data-les="${esc(x.l[0])}" ${lock?'disabled':''}><span class="ck2">${dn?ic('check',13):nxt?ic('play',12):''}</span><span class="t">${esc(x.l[1])}</span><span class="sm muted num">${x.l[2]} min</span></button>`}).join('')}</div>`:`<p class="sm muted" style="margin:0 0 10px">${r.ck?'Marca este passo no Dossiê quando tiveres a resposta da universidade.':'Esta etapa acompanha-te depois da candidatura.'}</p><button type="button" class="btn gh sm" data-st="${hasAgent()?'dossie':'planos'}">${hasAgent()?'Abrir Dossiê':'Ver planos'}</button>`}</div></li>`}).join('')}</ol></section>`}
'''
R("function journey(){", HELPERS + "\nfunction journey(){")

# Página de módulo: progresso e botão para continuar
R("""return`<div><button type="button" class="back" data-st="aulas">← Todas as aulas</button></div><div class="ph"><div><h1>${esc(m.name)}</h1><p>${esc(m.n)} · ${ls.length} aulas</p></div></div>""",
  """const dn0=ls.filter(l=>S.done.includes(l[0])).length,nxl=ls.find(l=>!S.done.includes(l[0]));
return`<div><button type="button" class="back" data-st="aulas">← Todas as aulas</button></div><div class="ph"><div><h1>${esc(m.name)}</h1><p>${esc(m.n)} · ${dn0} de ${ls.length} aulas concluídas</p></div>${u&&nxl?`<button type="button" class="btn or" data-les="${esc(nxl[0])}">${ic('play',16)} ${dn0?'Continuar':'Começar'}</button>`:''}</div>${u?`<div class="bar" style="height:6px"><i style="width:${ls.length?Math.round(dn0/ls.length*100):0}%"></i></div>`:''}""")

# Aula: barra de ação inferior no telemóvel (anterior, concluir, seguinte) e lista de aulas
R("""const tab=S.ltab;const pos=dn&&!S.pos[c]?dur*60:(S.pos[c]||0);""", """const tab=S.ltab;const pos=dn&&!S.pos[c]?dur*60:(S.pos[c]||0);const pv=ls[i-1];""")
R("""</button>`}).join('')}</div></div>
</div></div>`}

function vMateriais(){""", """</button>`}).join('')}</div></div>
</div></div>
<div class="lbar" role="toolbar" aria-label="Navegar na aula"><button type="button" class="lb" ${pv?`data-les="${esc(pv[0])}"`:'disabled'} aria-label="Aula anterior">${ic('chev',20)}</button><button type="button" class="lb lst" data-lsheet aria-label="Lista de aulas do módulo"><span class="num">${i+1}/${ls.length}</span></button><button type="button" class="btn ${dn?'gh':'or'} lbd" data-dodone>${dn?ic('check',16)+' Concluída':'Marcar como concluída'}</button><button type="button" class="lb" ${nx?`data-les="${esc(nx[0])}"`:'disabled'} aria-label="Aula seguinte" style="transform:scaleX(-1)">${ic('chev',20)}</button></div>`}

function vMateriais(){""")

UX_CSS = r'''
<style>
/* Início */
.hi h1{font-size:clamp(26px,3vw,34px);letter-spacing:-.03em;line-height:1.1}
.hi p{margin:6px 0 0;color:var(--mute);font-size:15px}
.hi .demo{margin-top:10px}
.nx{display:flex;gap:20px;align-items:center;justify-content:space-between;padding:22px 24px;border-radius:20px;color:#fff;background:linear-gradient(135deg,#0F2F57,#0A2142 60%,#08192f);position:relative;overflow:hidden;box-shadow:0 12px 30px -12px #0a214299}
.nx::after{content:"";position:absolute;right:-60px;top:-60px;width:220px;height:220px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Ccircle cx='20' cy='20' r='18' fill='none' stroke='%23ffffff' stroke-opacity='.12' stroke-width='.6'/%3E%3Ccircle cx='20' cy='20' r='13' fill='none' stroke='%23ffffff' stroke-opacity='.1' stroke-width='.5' stroke-dasharray='1 2'/%3E%3Cpath d='M20 6l3 11 11 3-11 3-3 11-3-11-11-3 11-3z' fill='%23F0921C' fill-opacity='.18'/%3E%3C/svg%3E") center/contain no-repeat;pointer-events:none}
.nx.warn{background:linear-gradient(135deg,#5a2a05,#3a1c06)}
.nxb{position:relative;z-index:1;min-width:0}
.nxk{font:600 13px Inter,sans-serif;color:#F7B04F}
.nx h2{font-size:clamp(20px,2.4vw,26px);line-height:1.2;margin:6px 0 6px;color:#fff;letter-spacing:-.02em}
.nx p{margin:0;color:#C9D5E6;font-size:14.5px}
.nxp{display:flex;align-items:center;gap:10px;margin-top:14px;max-width:340px}.nxp .bar{flex:1;background:#ffffff22}.nxp span{font-size:13px;color:#C9D5E6}
.nxg{position:relative;z-index:1;min-height:48px;padding:12px 20px;font-size:15.5px;flex:none}
/* Caminho */
.route .ch{flex-wrap:wrap;row-gap:4px}
.rt{list-style:none;margin:0;padding:6px 12px 12px}
.rs{position:relative}
.rs:not(:last-child)::before{content:"";position:absolute;left:29px;top:46px;bottom:-6px;width:2px;background:var(--line)}
.rs.done:not(:last-child)::before{background:var(--navy)}
:root[data-eff=dark] .rs.done:not(:last-child)::before{background:#7DB2F5}
.rh{width:100%;display:flex;align-items:center;gap:14px;border:0;background:none;padding:10px 8px;border-radius:14px;text-align:left;color:var(--ink);min-height:56px}
.rh:hover{background:var(--soft)}
.node{width:38px;height:38px;flex:none;border-radius:50%;display:grid;place-items:center;font:700 14px "Plus Jakarta Sans",sans-serif;border:2px solid var(--line);background:var(--card);color:var(--mute);position:relative;z-index:1}
.rs.done .node{background:var(--navy);border-color:var(--navy);color:#fff}
:root[data-eff=dark] .rs.done .node{background:#1F5FAE;border-color:#1F5FAE}
.rs.cur .node{background:#F0921C;border-color:#F0921C;color:#0A2142;box-shadow:0 0 0 6px color-mix(in srgb,#F0921C 20%,transparent)}
.rn{flex:1;min-width:0;display:grid;gap:2px}.rn b{font:700 16px "Plus Jakarta Sans",sans-serif;letter-spacing:-.01em}
.rp{font-size:13.5px;color:var(--mute);display:inline-flex}
.chev{color:var(--mute);transition:transform .25s;flex:none}
.rs.open .chev{transform:rotate(180deg)}
.rb{display:none;padding:2px 8px 14px 60px}
.rs.open .rb{display:block;animation:rbIn .28s ease both}
@keyframes rbIn{from{opacity:0;transform:translateY(-4px)}}
.rl{display:grid;gap:2px}
.rli{display:flex;align-items:center;gap:12px;border:0;background:none;padding:9px 10px;border-radius:12px;text-align:left;color:var(--ink);min-height:44px;width:100%}
.rli:hover:not(:disabled){background:var(--soft)}
.rli:disabled{opacity:.55}
.rli .t{flex:1;min-width:0;font-size:14.5px}
.ck2{width:22px;height:22px;flex:none;border-radius:50%;border:2px solid var(--line);display:grid;place-items:center;color:#fff}
.rli.ok .ck2{background:var(--ok);border-color:var(--ok)}
.rli.ok .t{color:var(--mute)}
.rli.nx2{background:color-mix(in srgb,#F0921C 10%,transparent)}
.rli.nx2 .ck2{border-color:#F0921C;color:#F0921C}
.rli.nx2 .t{font-weight:600}
.rlock{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:12px;border-radius:12px;background:var(--soft);margin-bottom:10px;font-size:14px;color:var(--mute)}
.rlock .btn{margin-left:auto}
/* Três números */
.trio{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.tri{display:grid;gap:6px;align-content:start;text-align:left;border:1px solid var(--line);background:var(--card);border-radius:16px;padding:16px;color:var(--ink);box-shadow:var(--sh)}
.tri:hover{border-color:color-mix(in srgb,var(--blue) 40%,var(--line))}
.tri b{font:700 26px "Plus Jakarta Sans",sans-serif;letter-spacing:-.02em}.tri b small{font-size:15px;color:var(--mute);font-weight:600}
.wk2{display:flex;gap:5px}.wk2 i{flex:1;height:8px;border-radius:4px;background:var(--line)}.wk2 i.on{background:#F0921C}
/* Aula */
.lbar{display:none}
@media(max-width:760px){
 .nx{flex-direction:column;align-items:stretch;padding:20px;border-radius:22px}
 .nxg{width:100%}
 .rt{padding:4px 6px 10px}
 .rb{padding-left:54px}
 .rs:not(:last-child)::before{left:26px}
 .trio{grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
 .tri{padding:12px;border-radius:16px}.tri b{font-size:20px}.tri .sm{font-size:12px}
 .mc .cover{height:84px!important;min-height:0!important}
 body.inlesson .tabbar{display:none}
 body.inlesson .page{padding-bottom:calc(92px + env(safe-area-inset-bottom))!important}
 body.inlesson .lw>div:last-child{display:none}
 body.inlesson .toast{bottom:calc(88px + env(safe-area-inset-bottom))!important}
 .lbar{display:flex;gap:8px;align-items:center;position:fixed;left:0;right:0;bottom:0;z-index:40;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:color-mix(in srgb,var(--card) 92%,transparent);backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);border-top:1px solid var(--line)}
 .lb{width:46px;height:46px;flex:none;border-radius:14px;border:1px solid var(--line);background:var(--card);color:var(--ink);display:grid;place-items:center}
 .lb:disabled{opacity:.35}
 .lb.lst{width:auto;padding:0 12px;font:700 14px Inter,sans-serif}
 .lbd{flex:1;min-height:46px;border-radius:14px}
 .lw{transition:transform .2s ease,opacity .2s}
 .lw.sw-l{transform:translateX(-24px);opacity:.4}.lw.sw-r{transform:translateX(24px);opacity:.4}
 .sheet-p .chap button{min-height:50px}
}
</style>
</style>'''.replace('</style>\n</style>','</style>')
R('</style>\n</head>', '</style>'+UX_CSS + '\n</head>')

UX_JS = r'''
/* ---------- Início e aulas: interações ---------- */
document.addEventListener('click',e=>{const t=e.target.closest('[data-rs],[data-dodone],[data-lsheet]');if(!t)return;
 if(t.dataset.rs!=null){const i=+t.dataset.rs;S.rOpen=S.rOpen===i?-1:i;const li=t.closest('.rs');document.querySelectorAll('.rs.open').forEach(x=>{if(x!==li){x.classList.remove('open');x.querySelector('.rh').setAttribute('aria-expanded','false')}});li.classList.toggle('open',S.rOpen===i);t.setAttribute('aria-expanded',S.rOpen===i);if(S.rOpen===i&&isMob())setTimeout(()=>li.scrollIntoView({behavior:'smooth',block:'nearest'}),60);return}
 if(t.hasAttribute('data-dodone')){buzz();$('doneBtn')?.click();return}
 if(t.hasAttribute('data-lsheet')){const x=allLes().find(a=>a.l[0]===S.lesson);if(!x)return;const ls=modLes(x.m);$('sheetIn').innerHTML=`<div class="su" style="border:0;padding-bottom:6px"><span style="min-width:0"><b>${esc(x.m.name)}</b><span class="sm muted">${ls.filter(l=>S.done.includes(l[0])).length} de ${ls.length} concluídas</span></span></div><div class="chap">${ls.map((l,j)=>{const d=S.done.includes(l[0]);return`<button type="button" data-les="${esc(l[0])}" ${l[0]===S.lesson?'aria-current="true"':''}><span class="n ${d?'ok':''}">${d?'✓':j+1}</span><span class="sm" style="font-weight:${l[0]===S.lesson?600:400}">${esc(l[1])}</span><span class="sm muted num">${l[2]}′</span></button>`}).join('')}</div>`;$('sheet').classList.add('on');$('sheet').setAttribute('aria-hidden','false');return}});
document.addEventListener('click',e=>{if(e.target.closest('#sheet .chap [data-les]'))setTimeout(closeSheet,60)});
/* deslizar para mudar de aula */
(()=>{let x0=null,y0=0,dx=0;document.addEventListener('touchstart',e=>{if(!isMob()||!S.lesson||location.hash!=='#aluno')return;if(e.target.closest('video,textarea,input,.tabs,.player,#sheet,.lbar'))return;x0=e.touches[0].clientX;y0=e.touches[0].clientY;dx=0},{passive:true});
 document.addEventListener('touchmove',e=>{if(x0==null)return;dx=e.touches[0].clientX-x0;const dy=e.touches[0].clientY-y0;if(Math.abs(dy)>Math.abs(dx)){x0=null;return}const lw=document.querySelector('.lw');if(lw)lw.style.transform=`translateX(${Math.max(-40,Math.min(40,dx/3))}px)`},{passive:true});
 document.addEventListener('touchend',()=>{if(x0==null)return;x0=null;const lw=document.querySelector('.lw');if(lw)lw.style.transform='';if(Math.abs(dx)<80)return;const x=allLes().find(a=>a.l[0]===S.lesson);if(!x)return;const ls=modLes(x.m),i=ls.findIndex(l=>l[0]===S.lesson),to=ls[i+(dx<0?1:-1)];if(!to)return;buzz();S.lesson=to[0];S.ltab='resumo';rerender();scrollTo(0,0)})})();
'''
R('/* Arranque */\nlet BOOTED=false;', UX_JS + '\n/* Arranque */\nlet BOOTED=false;')
# marcar o corpo quando se está numa aula (esconde a barra inferior no telemóvel)
R("function renderAluno(){queueMicrotask(renderTabs);", "function renderAluno(){queueMicrotask(renderTabs);document.body.classList.toggle('inlesson',!!S.lesson&&S.sTab==='aulas');")
R("addEventListener('hashchange',()=>{closeSheet();renderTabs()});", "addEventListener('hashchange',()=>{closeSheet();renderTabs();if(location.hash!=='#aluno')document.body.classList.remove('inlesson')});")
R("const P={home:'", "const P={chev:'<path d=\"m15 18-6-6 6-6\"/>',home:'")
R(" body.inlesson .lw>div:last-child{display:none}", " body.inlesson .lw>div:last-child{display:none!important}")
R(".tabbar,.sheet,.ptr,.mbar{display:none}", ".tabbar,.sheet,.ptr{display:none}.mbar{display:none!important}")
R(" .mbar{display:inline-flex;", " .mbar{display:inline-flex!important;")
R(".rli.ok .ck2{background:var(--ok);border-color:var(--ok)}", ".rli.ok .ck2{background:var(--ok);border-color:var(--ok)}\n.ck2 svg{width:13px;height:13px;stroke:currentColor;stroke-width:3}\n.rli.ok .ck2{color:#fff}")
R("const NAVA=[['painel','Painel','home']", "const NAVA=[['painel','Início','home']")
