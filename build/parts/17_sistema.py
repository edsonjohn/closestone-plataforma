# Sistema visual único: escala de letra, cantos e sombras. Corre no fim e normaliza todo o CSS.
import re as _r
# nome da fonte sem aspas: com aspas partia os estilos escritos dentro de style="..."
h = h.replace('"Schibsted Grotesk"', 'Schibsted Grotesk')
_FS = {'11px':'12px','11.5px':'12px','12.5px':'13px','13.5px':'14px','14.5px':'15px','15.5px':'16px','16.5px':'16px','17px':'18px','17.5px':'18px','19px':'20px','21px':'22px','26px':'28px','27px':'28px'}
_RD2 = {'5px':'8px','6px':'8px','7px':'8px','9px':'12px','10px':'12px','11px':'12px','14px':'16px','15px':'16px','18px':'20px','22px':'20px','99px':'999px'}
def _norm(c):
    c = _r.sub(r'font-size:([\d.]+px)', lambda m: 'font-size:' + _FS.get(m[1], m[1]), c)
    c = _r.sub(r'(font:(?:normal )?\d{3} )([\d.]+px)', lambda m: m[1] + _FS.get(m[2], m[2]), c)
    c = _r.sub(r'border-radius:([\d.]+px)(?=[;}!"])', lambda m: 'border-radius:' + _RD2.get(m[1], m[1]), c)
    return c
h = _r.sub(r'<style.*?</style>', lambda m: _norm(m[0]), h, flags=_r.S)
h = _r.sub(r'style="[^"]*"', lambda m: _norm(m[0]), h)
# milhares separados: 4 490 MZN
R("const fmt=n=>Math.round(n).toLocaleString('pt-PT');", "const fmt=n=>String(Math.round(n)).replace(/\\B(?=(\\d{3})+$)/g,'\\u00a0');")
R('<span class="sm muted">${esc(a.txt)}</span><span class="sm muted">${dd(a.d)} · para', '<span class="sm muted">${esc(a.txt)}</span><br><span class="sm muted">${dd(a.d)} · para')
# preço do plano com IA também se edita em Definições
R("</tr></thead><tbody>${PLANS.slice(0,3).map(pl=>`<tr><td><b", "</tr></thead><tbody>${ALLP.slice(0,4).map(pl=>`<tr><td><b")
# menu com o mesmo logótipo do site
h, _n = _r.subn(r'(<aside class="side">\s*<a class="brand" href="/" aria-label=")CloseStone">.*?</a>', r'\1CloseStone, página inicial"><img src="/logo.webp" alt="" width="34" height="34"><span class="bw">CloseStone</span></a>', h, flags=_r.S)
if _n != 2: MISS.append('logo do menu x%d' % _n)

h = _r.sub(r'<span style="width:38px;height:38px;border-radius:12px;background:\$\{(COV\[i(?:%COV\.length)?\])\};flex:none"></span>', lambda m: '<span class="swn" style="background:${'+m[1]+'}">${((m.n||"").match(/\\d+\\w?/)||["+"])[0]}</span>', h)
if h.count('class="swn"')<1: MISS.append('swn')
_SY = r'''<style>
html:root{--r1:8px;--r2:12px;--r3:16px;--r4:20px;
 --line:light-dark(#E4EAF2,#22304A);
 --sh:0 1px 2px light-dark(#0A21420a,#0005),0 8px 20px -12px light-dark(#0A21421f,#0008);
 --sh2:0 2px 4px light-dark(#0A21420a,#0005),0 18px 36px -16px light-dark(#0A214233,#000b);
 --sh3:0 4px 10px light-dark(#0A21420f,#0006),0 32px 64px -20px light-dark(#0A21424d,#000d)}
html body{font-size:16px;line-height:1.55;letter-spacing:-.006em;font-optical-sizing:auto;text-rendering:optimizeLegibility}
/* títulos */
html .page{gap:24px;padding:clamp(20px,3vw,40px)}
html .ph h1{font-size:clamp(28px,2.7vw,38px);font-weight:700;letter-spacing:-.035em;line-height:1.08;text-wrap:balance}
html .ph p{font-size:16px;margin-top:8px;max-width:92ch}
html .path h2{font-size:22px;font-weight:700;letter-spacing:-.025em}
html .ch{padding:18px 22px}
html .ch h2,html .card h2{letter-spacing:-.02em}
html .ch h2{font-size:18px;font-weight:650}
html .cp{padding:22px}
html .cp h3,html .mb h3,html .pl h3{font-size:18px;font-weight:650;letter-spacing:-.018em;line-height:1.25}
html .num,html .pp{font-variant-numeric:tabular-nums}
html .pp{font-size:28px;font-weight:700;letter-spacing:-.025em}
html .plg .pl .pp{font-size:24px!important}
html .plg .pl{padding:22px 20px}
html .pp .sm{letter-spacing:0;font-weight:500}
html .st .v{font-size:30px;font-weight:700;letter-spacing:-.035em}
html th{font-size:13px;font-weight:600;letter-spacing:0;padding:12px 18px}
html td{padding:14px 18px}html td:first-child,html th:first-child{padding-left:22px}html td .acts{flex-wrap:nowrap}
/* cartões */
html .card,html .tri{border-radius:var(--r4);border:1px solid var(--line);box-shadow:var(--sh)}
html .card .card{box-shadow:none;border-radius:var(--r3)}
html .bnr{border-radius:var(--r4);padding:16px 20px;box-shadow:none}
html .hero2,html .nx{border-radius:24px;box-shadow:none;background:radial-gradient(60% 120% at 92% 0%,#1D4580,transparent 70%),#0A2142!important}
html button.card,html .mc{transition:transform .2s,box-shadow .2s,border-color .2s}
@media(hover:hover){html button.card:hover,html .mc:hover,html .tri:hover{box-shadow:var(--sh2);transform:translateY(-2px);border-color:light-dark(#CBD7E6,#3A4F73)}}
html .pl.hot{box-shadow:var(--sh2)}
/* capas dos módulos */
html .cover{height:116px;padding:18px 20px}
html .cover::after{background:radial-gradient(80% 130% at 100% 0%,#ffffff24,transparent 65%);mask-image:none}
html .cover code{font-size:14px;font-weight:600;opacity:1}
html .cover>span:not(.lk){font-size:14px!important;font-weight:500!important;opacity:.82!important}
html .mb{padding:18px 20px 20px;gap:12px}
html .swn{width:42px;height:42px;border-radius:var(--r2);flex:none;display:grid;place-items:center;color:#fff;font-size:16px;font-weight:700;letter-spacing:-.02em}
html .mhd .tag,html .score .tag{flex:none;align-self:center;white-space:nowrap}
html .score .tag{align-self:start;height:max-content}
html .post{border-radius:inherit}html .modq .post{border-radius:0}
html .sheet:not(.on) .sheet-p{box-shadow:none}
/* botões: todos em cápsula, dois tamanhos */
html .btn{border-radius:999px;font-weight:600;letter-spacing:-.01em;min-height:44px;padding:10px 20px;box-shadow:none}
html .btn.sm{min-height:36px;padding:7px 15px;font-size:14px}
html .btn.gh{border:1px solid light-dark(#D5DEEA,#33445F);box-shadow:none}
html .btn.gh:not([disabled]):hover{border-color:light-dark(#0A2142,#9DBCE8);background:var(--card)}
html .btn:not(.gh):not(.or):not([style]):hover{filter:brightness(1.12)}
html .btn.or:hover{background:#F6A23A}
html .ibtn{border-radius:50%;width:40px;height:40px}
html .srch{border-radius:999px;padding:0 14px;min-height:40px}
html .kbd{border-radius:6px;font-size:12px}
/* campos e etiquetas */
html .in,html .sel,html select.in,html textarea.in{border-radius:var(--r2);border-width:1px;border-color:light-dark(#D3DCE8,#33445F)}
html .lbl{font-size:14px;font-weight:600}
html .tag{font-size:13px;font-weight:600;padding:3px 10px;line-height:1.4;border-radius:999px}
html .bar{height:7px;border-radius:999px}
html .fchips button{border-radius:999px;font-size:14px;font-weight:500}
/* menu lateral */
html .side .brand{gap:11px;padding:6px 10px 20px}
html .side .brand img{width:34px;height:34px;flex:none}
html .side .bw{display:block;font-size:20px;font-weight:700;letter-spacing:-.03em;color:#fff}
html .app.mini .side .bw{display:none}
html .nav button{border-radius:var(--r2);font-size:15px;min-height:42px;padding:9px 13px}
html .slab{font-size:13px}
/* camadas por cima da página */
html .pop,html .toast,html .modal>.card,html .modal>form.card,html .drawer{box-shadow:var(--sh3)}
html .pop{border-radius:var(--r4)}
html .toast{border-radius:var(--r3)}
@media(max-width:760px){
 html .page{padding-left:16px!important;padding-right:16px!important;padding-top:20px!important;gap:18px}
 html .ph h1{font-size:28px}html .ph p{font-size:15px;margin-top:6px}
 html .ch{padding:16px 18px}html .cp{padding:18px}
 html .bnrs.multi{margin-inline:-16px;padding-inline:16px;max-width:100vw}
 html .btn.sm{min-height:40px}
 html .hero2,html .nx{border-radius:var(--r4)}
 html .stack td,html .stack td:first-child{padding:4px 16px 4px calc(16px + 8em)}
 html .modq .post{flex:1 1 100%}html .modb{flex:1 1 100%;flex-direction:row;flex-wrap:wrap;align-items:center;justify-content:flex-start}
 html .drow .btn{white-space:nowrap;flex:none}
 html .tbar::before{width:32px;height:32px;border-radius:0;background:url(/logo.webp) center/contain no-repeat}
 html .tbar .ibtn{border-radius:50%}
 html .fchips{flex-wrap:nowrap;overflow-x:auto;margin-inline:-16px;padding-inline:16px;max-width:100vw;scrollbar-width:none}
 html .stats{grid-template-columns:1fr 1fr;gap:12px}
 html .mhd{flex-wrap:wrap;row-gap:10px}html .mhd .tag{margin-left:56px}
 html .tabs{padding:12px;gap:4px;scroll-snap-type:none}html .tabs button{flex:none;white-space:nowrap;border:0;margin:0;min-height:38px;padding:8px 13px;border-radius:999px}
}
</style>
'''
R('<script src="/supabase.js">', _SY + '<script src="/supabase.js">')
