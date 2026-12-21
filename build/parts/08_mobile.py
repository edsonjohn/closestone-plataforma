# Versão de telemóvel com aspeto e toque de app
MOBILE_HTML = r'''
<nav class="tabbar" id="tabbar" aria-label="Navegação principal"></nav>
<div class="sheet" id="sheet" aria-hidden="true"><div class="sheet-bd" data-sheetx></div><div class="sheet-p" role="dialog" aria-modal="true" aria-label="Mais opções"><div class="grab" aria-hidden="true"></div><div id="sheetIn"></div></div></div>
<div class="ptr" id="ptr" aria-hidden="true"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M21 12a9 9 0 1 1-3-6.7"/><path d="M21 3v6h-6"/></svg></div>
<div class="scrim" id="scrim"></div>'''
R('\n<div class="scrim" id="scrim"></div>', MOBILE_HTML)

MOBILE_CSS = r'''
<style>
.tabbar,.sheet,.ptr,.mbar{display:none}
@media(max-width:760px){
 html{-webkit-tap-highlight-color:transparent}
 body{overscroll-behavior-y:contain}
 .app{grid-template-columns:1fr!important}
 .app>.side{display:none!important}
 .tbar{position:sticky;top:0!important;height:56px;padding:0 10px 0 14px;gap:6px;z-index:20;transition:transform .28s cubic-bezier(.2,.7,.2,1),box-shadow .2s;border-bottom:1px solid transparent;background:color-mix(in srgb,var(--bg) 82%,transparent);backdrop-filter:saturate(1.4) blur(14px);-webkit-backdrop-filter:saturate(1.4) blur(14px)}
 .tbar.sc{border-bottom-color:var(--line)}
 .tbar.hide{transform:translateY(-100%)}
 .tbar::before{content:"";width:28px;height:28px;flex:none;border-radius:8px;background:#0A2142 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Cpath d='M20 6l3 11 11 3-11 3-3 11-3-11-11-3 11-3z' fill='%23F0921C'/%3E%3C/svg%3E") center/20px no-repeat}
 .crumb{font-size:0;flex:1;min-width:0;overflow:hidden;white-space:nowrap;text-overflow:ellipsis}
 .crumb b{font:700 17px/1 "Plus Jakarta Sans",sans-serif;letter-spacing:-.02em;color:var(--ink)}
 .srch,.tbar .btn,.tbar .demo{display:none!important}
 .tbar .ibtn{width:40px;height:40px;border-radius:12px}
 .mbar{display:inline-flex;width:36px;height:36px;border-radius:50%;border:0;padding:0;align-items:center;justify-content:center;font:700 13px "Plus Jakarta Sans",sans-serif;color:#fff;flex:none;margin-left:2px}
 .page{padding:14px 14px calc(96px + env(safe-area-inset-bottom))!important;gap:14px}
 .ph{gap:8px}.ph h1{font-size:27px;letter-spacing:-.03em;line-height:1.1}.ph p{font-size:14px;margin-top:4px}
 .card{border-radius:18px}
 .kp{padding:16px}
 .bnr{padding:12px 12px 12px 14px;gap:10px;border-radius:16px;flex-wrap:nowrap;align-items:flex-start}
 .bnr .bic{width:34px;height:34px;flex:none}
 .bnr .bt{flex:1;min-width:0}
 .bnr .bt b{font-size:14.5px;line-height:1.3;display:block}
 .bnr .bt .sm{font-size:13px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
 .bnr>.btn{flex:none;align-self:center;min-height:36px;padding:7px 12px;font-size:13px}
 .hero2{border-radius:20px}
 .tabs{padding:10px 10px 6px;gap:6px;border-bottom:0;scroll-snap-type:x mandatory;scrollbar-width:none}
 .tabs::-webkit-scrollbar{display:none}
 .tabs button{border-radius:999px;padding:8px 15px;min-height:38px;border:0;background:var(--soft);color:var(--mute);scroll-snap-align:start;margin:0;font-size:14px}
 .tabs button[aria-selected=true]{background:var(--navy);color:#fff}
 .fchips,.grp{scrollbar-width:none;flex-wrap:nowrap;overflow-x:auto;-webkit-overflow-scrolling:touch}
 .fchips::-webkit-scrollbar,.grp::-webkit-scrollbar{display:none}
 .fchips button{flex:none}
 .post{display:block!important;padding:16px}
 .post .who{display:flex;gap:10px;align-items:center}
 .post .ptxt{margin:10px 0 6px}
 .pact{flex-wrap:wrap}
 .player{border-radius:16px;margin-inline:-2px}
 .modal{align-items:flex-end!important;padding:0!important}
 .modal>.card,.modal>form.card{max-width:none!important;width:100%;border-radius:22px 22px 0 0;max-height:92vh;padding-bottom:env(safe-area-inset-bottom);animation:sheetUp .34s cubic-bezier(.2,.8,.2,1) both}
 .drawer{width:100%!important;border-radius:22px 22px 0 0;top:auto!important;height:92vh}
 .toast{bottom:calc(84px + env(safe-area-inset-bottom))!important}
 .btn,.ibtn,.tabbar button,.sheet-p .si,.fchips button,.tabs button,[data-mod],[data-les],[data-stu],.cl{transition:transform .14s ease,background-color .2s,opacity .2s}
 .btn:active,.ibtn:active,.fchips button:active,.tabs button:active{transform:scale(.95)}
 [data-mod]:active,[data-les]:active,.cl:active,.sheet-p .si:active{transform:scale(.98)}
 .tabbar{display:grid;grid-template-columns:repeat(5,1fr);position:fixed;left:0;right:0;bottom:0;z-index:40;padding:6px 6px calc(6px + env(safe-area-inset-bottom));background:color-mix(in srgb,var(--card) 88%,transparent);backdrop-filter:saturate(1.5) blur(18px);-webkit-backdrop-filter:saturate(1.5) blur(18px);border-top:1px solid var(--line)}
 .tabbar button{border:0;background:none;display:grid;justify-items:center;gap:3px;padding:4px 0 2px;color:var(--mute);font:600 11px/1.1 Inter,sans-serif;min-height:54px;position:relative}
 .tabbar .ti{width:58px;height:30px;border-radius:15px;display:grid;place-items:center;transition:background-color .25s,color .25s,transform .25s cubic-bezier(.3,1.4,.5,1)}
 .tabbar .ti svg{width:22px;height:22px}
 .tabbar button[aria-current=page]{color:var(--ink)}
 .tabbar button[aria-current=page] .ti{background:color-mix(in srgb,var(--orange) 22%,transparent);color:light-dark(#A85A00,#F7B04F)}
 .tabbar button:active .ti{transform:scale(.88)}
 .tabbar .bd{position:absolute;top:2px;left:calc(50% + 8px);min-width:18px;height:18px;padding:0 5px;border-radius:9px;background:var(--orange);color:#0A2142;font:700 11px/18px Inter,sans-serif;text-align:center}
 .sheet{display:block;position:fixed;inset:0;z-index:60;pointer-events:none}
 .sheet-bd{position:absolute;inset:0;background:#06142a80;opacity:0;transition:opacity .25s}
 .sheet-p{position:absolute;left:0;right:0;bottom:0;background:var(--card);border-radius:24px 24px 0 0;padding:8px 14px calc(16px + env(safe-area-inset-bottom));transform:translateY(105%);transition:transform .34s cubic-bezier(.2,.8,.2,1);max-height:88vh;overflow:auto;box-shadow:0 -10px 40px #0003}
 .sheet.on{pointer-events:auto}.sheet.on .sheet-bd{opacity:1}.sheet.on .sheet-p{transform:none}
 .grab{width:40px;height:5px;border-radius:3px;background:var(--line);margin:4px auto 12px}
 .sheet-p .su{display:flex;gap:12px;align-items:center;padding:6px 4px 14px;border-bottom:1px solid var(--line);margin-bottom:8px}
 .sheet-p .su .av{width:44px;height:44px;font-size:16px}
 .sheet-p .su b{font:700 16px "Plus Jakarta Sans",sans-serif;display:block}
 .sheet-p .sg{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:6px 0 10px}
 .sheet-p .si{border:1px solid var(--line);background:var(--card2);border-radius:16px;padding:14px 6px;display:grid;justify-items:center;gap:8px;font:600 12.5px Inter,sans-serif;color:var(--ink);position:relative}
 .sheet-p .si svg{width:22px;height:22px;color:var(--blue)}
 .sheet-p .si[aria-current=page]{border-color:var(--orange);background:color-mix(in srgb,var(--orange) 10%,var(--card))}
 .sheet-p .si .bd{position:absolute;top:8px;right:10px;min-width:18px;height:18px;padding:0 5px;border-radius:9px;background:var(--orange);color:#0A2142;font:700 11px/18px Inter,sans-serif}
 .sheet-p .sr{display:flex;align-items:center;gap:12px;width:100%;border:0;background:none;padding:13px 6px;font:500 15px Inter,sans-serif;color:var(--ink);border-radius:12px;text-align:left;text-decoration:none}
 .sheet-p .sr:active{background:var(--soft)}
 .sheet-p .sr svg{width:20px;height:20px;color:var(--mute)}
 .sheet-p .sr.out{color:var(--danger)}.sheet-p .sr.out svg{color:var(--danger)}
 .ptr{display:grid;place-items:center;position:fixed;top:8px;left:50%;width:40px;height:40px;margin-left:-20px;border-radius:50%;background:var(--card);color:var(--orange);box-shadow:0 6px 20px #0003;z-index:25;transform:translateY(-70px);opacity:0;pointer-events:none}
 .ptr.spin svg{animation:sp .8s linear infinite}
 .enter>*{animation-duration:.36s}
}
@keyframes sheetUp{from{transform:translateY(40%);opacity:.4}}
@media (prefers-reduced-motion:reduce){.tbar,.sheet-p,.tabbar .ti{transition:none}}
</style>
</head>'''
R('</style>\n</head>', '</style>'+MOBILE_CSS)

# Avatar no topo (abre a folha "Mais")
R('<header class="tbar"><span class="crumb" id="crumbA"></span>', '<header class="tbar"><span class="crumb" id="crumbA"></span>')

MOBILE_JS = r'''
/* ---------- Telemóvel: barra inferior, folha "Mais", gestos ---------- */
const isMob=()=>matchMedia('(max-width:760px)').matches;
const buzz=()=>{try{navigator.vibrate?.(6)}catch(_){}};
const ICM='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="5" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="19" cy="12" r="1.6"/></svg>';
const ICO={moon:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z"/></svg>',out:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3M10 17l-5-5 5-5M5 12h11"/></svg>',search:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',swap:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M7 7h13l-4-4M17 17H4l4 4"/></svg>',site:'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>'};
function mobTabs(){const adm=location.hash==='#admin';
 if(adm){const pend=SALES.filter(s=>s.st==='Pendente').length;return{main:[['geral','Início','chart'],['vendas','Vendas','cart',pend],['alunos','Alunos','users'],['conteudos','Aulas','up']],more:[['dossies','Dossiês','file',S.odocs.filter(d=>d.st==='rev').length],['comunidade','Comunidade','chat',(S.posts||[]).filter(p=>p.rep||p.pend).length],['avisos','Avisos','bell'],['definicoes','Definições','gear']],attr:'at',cur:S.aTab}}
 const ag=hasAgent();return{main:[['painel','Início','home'],['aulas','Aulas','play'],ag?['dossie','Dossiê','spark']:['materiais','Materiais','file'],['comunidade','Comunidade','users']],more:[ag?['materiais','Materiais','file']:['dossie','Dossiê','spark'],['planos','Planos','card'],['conta','Conta','user']],attr:'st',cur:S.sTab}}
function renderTabs(){const tb=$('tabbar');if(!tb)return;const h=location.hash;if(h!=='#aluno'&&h!=='#admin'){tb.innerHTML='';return}
 const T=mobTabs();const inMore=T.more.some(x=>x[0]===T.cur);
 tb.innerHTML=T.main.map(([k,t,i,n])=>`<button type="button" data-${T.attr}="${k}" ${T.cur===k?'aria-current="page"':''}><span class="ti">${ic(i)}</span>${t}${n?`<span class="bd">${n}</span>`:''}</button>`).join('')+`<button type="button" data-more ${inMore?'aria-current="page"':''}><span class="ti">${ICM}</span>Mais${T.more.some(x=>x[3])?'<span class="bd">•</span>':''}</button>`;
 document.querySelectorAll('.tbar').forEach(b=>{let a=b.querySelector('.mbar');if(!a){a=document.createElement('button');a.type='button';a.className='mbar';a.dataset.more='';a.setAttribute('aria-label','Perfil e mais opções');b.appendChild(a)}a.textContent=ini(S.name||'?');a.style.background=avc(S.name||'?')})}
function openSheet(){const T=mobTabs(),adm=location.hash==='#admin';
 $('sheetIn').innerHTML=`<div class="su"><span class="av" style="background:${avc(S.name||'?')}">${ini(S.name||'?')}</span><span style="min-width:0"><b>${esc(S.name||'')}</b><span class="sm muted">${adm?'Administrador':esc(S.plan||'Sem plano')}${!adm&&S.exp?' · até '+dd(S.exp):''}</span></span></div>
 <div class="sg">${T.more.map(([k,t,i,n])=>`<button type="button" class="si" data-${T.attr}="${k}" ${T.cur===k?'aria-current="page"':''}>${ic(i)}${t}${n?`<span class="bd">${n}</span>`:''}</button>`).join('')}</div>
 <button type="button" class="sr" data-pal>${ICO.search}Procurar ${adm?'alunos e aulas':'aulas e materiais'}</button>
 <button type="button" class="sr" data-thm>${ICO.moon}Mudar tema claro / escuro</button>
 ${S.isAdmin?`<button type="button" class="sr" data-goto="${adm?'aluno':'admin'}">${ICO.swap}${adm?'Ver como aluno':'Voltar à administração'}</button>`:''}
 <a class="sr" href="/">${ICO.site}Ir para closestone.com</a>
 <button type="button" class="sr out" data-out2>${ICO.out}Sair</button>`;
 $('sheet').classList.add('on');$('sheet').setAttribute('aria-hidden','false')}
function closeSheet(){$('sheet').classList.remove('on');$('sheet').setAttribute('aria-hidden','true');$('sheet').querySelector('.sheet-p').style.transform=''}
document.addEventListener('click',async e=>{const t=e.target.closest('[data-more],[data-sheetx],[data-goto],[data-out2],.tabbar button,#sheet .si,#sheet .sr');if(!t)return;
 if(t.closest('.tabbar'))buzz();
 if(t.hasAttribute('data-more')){e.stopPropagation();$('sheet').classList.contains('on')?closeSheet():openSheet();return}
 if(t.hasAttribute('data-sheetx')){closeSheet();return}
 if(t.dataset.goto){closeSheet();location.hash=t.dataset.goto;return}
 if(t.hasAttribute('data-out2')){await sb.auth.signOut();location.hash='entrar';location.reload();return}
 if(t.closest('#sheet'))setTimeout(closeSheet,60)});
/* arrastar a folha para baixo para fechar */
(()=>{let y0=null,dy=0;const p=()=>$('sheet').querySelector('.sheet-p');
 document.addEventListener('touchstart',e=>{if(!e.target.closest('.sheet-p'))return;if(p().scrollTop>0)return;y0=e.touches[0].clientY;dy=0;p().style.transition='none'},{passive:true});
 document.addEventListener('touchmove',e=>{if(y0==null)return;dy=Math.max(0,e.touches[0].clientY-y0);p().style.transform=`translateY(${dy}px)`},{passive:true});
 document.addEventListener('touchend',()=>{if(y0==null)return;p().style.transition='';if(dy>90)closeSheet();else p().style.transform='';y0=null})})();
/* barra do topo esconde ao descer e volta ao subir */
(()=>{let ly=0;addEventListener('scroll',()=>{if(!isMob())return;const y=scrollY;document.querySelectorAll('.app.on .tbar').forEach(b=>{b.classList.toggle('sc',y>4);if(y>ly+6&&y>120)b.classList.add('hide');else if(y<ly-6)b.classList.remove('hide')});ly=y},{passive:true})})();
/* puxar para atualizar */
(()=>{let y0=null,d=0,busy=false;const el=()=>$('ptr');
 document.addEventListener('touchstart',e=>{if(!isMob()||busy||scrollY>0||$('sheet').classList.contains('on')||e.target.closest('.modal.on,.drawer.on,video,.tabs,.fchips'))return;if(location.hash!=='#aluno'&&location.hash!=='#admin')return;y0=e.touches[0].clientY;d=0},{passive:true});
 document.addEventListener('touchmove',e=>{if(y0==null)return;d=e.touches[0].clientY-y0;if(d<=0){el().style.opacity=0;return}const k=Math.min(d,120);el().style.opacity=Math.min(1,k/70);el().style.transform=`translateY(${k*.7-60}px) rotate(${k*3}deg)`},{passive:true});
 document.addEventListener('touchend',async()=>{if(y0==null)return;y0=null;if(d>80){busy=true;buzz();el().classList.add('spin');el().style.transform='translateY(20px)';try{await loadAll();rerender();toast('Atualizado.')}catch(err){toast(cleanErr(err))}busy=false;el().classList.remove('spin')}el().style.opacity=0;el().style.transform='translateY(-70px)'})})();
addEventListener('hashchange',()=>{closeSheet();renderTabs()});
'''
R('/* Arranque */\nlet BOOTED=false;', MOBILE_JS + '\n/* Arranque */\nlet BOOTED=false;')

# desenhar a barra sempre que uma página é desenhada
R("function renderAluno(){", "function renderAluno(){queueMicrotask(renderTabs);")
R("const svg=$('revSvg');ro.disconnect();if(svg){ro.observe(svg);drawRev()}bellB()}", "const svg=$('revSvg');ro.disconnect();if(svg){ro.observe(svg);drawRev()}bellB();renderTabs()}")
# a classe .on marca a app visível (para a barra que se esconde)

# Conflito: publicação fixada usava a classe .pin (das caixas de preço, 130px)
R("""<article class="post${p.pin?' pin':''}">""", """<article class="post${p.pin?' pinned':''}">""")
R(".post.pin{background:", ".post.pinned{background:")
R(" .post{display:block!important;padding:16px}", """ .post{display:block!important;padding:16px}
 .crumb{font-size:0!important}
 .tbar [data-thm]{display:none}
 .tabs button[aria-selected=true]{color:#fff!important}
 .bnr{display:grid!important;grid-template-columns:34px 1fr;column-gap:12px;row-gap:10px}
 .bnr>.btn{grid-column:2;justify-self:start;align-self:auto}
 .bnr .bt .sm{-webkit-line-clamp:3}
 .ch{flex-wrap:wrap;row-gap:8px}
 .drow{padding:14px 16px;gap:10px}
 .drow>div[style*="flex:1"]{flex:1 1 calc(100% - 50px)!important}
 .drow>.tag{margin-left:44px}
 .drow>.acts,.drow>label,.drow>.btn{margin-left:auto}
 .who{min-width:0}""")

# Avisos em carrossel no telemóvel
R(""" return h}
function certCard(){""", """ const n=(h.match(/class="bnr/g)||[]).length;return h?`<div class="bnrs${n>1?' multi':''}">${h}</div>`:''}
function certCard(){""")
R(" .who{min-width:0}", """ .who{min-width:0}
 .bnrs.multi{display:flex!important;overflow-x:auto;scroll-snap-type:x mandatory;gap:10px;margin-inline:-14px;padding:2px 14px 6px;scrollbar-width:none}
 .bnrs.multi::-webkit-scrollbar{display:none}
 .bnrs.multi>.bnr{flex:0 0 84%;scroll-snap-align:center}""")
