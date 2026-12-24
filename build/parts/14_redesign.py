# Redesign 2026-12: mesma linguagem do site (branco, azul-marinho, laranja) e fonte Schibsted Grotesk
import re as _re
_FF = '''<link rel="preload" href="/fonts/schibsted-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>@font-face{font-family:'Schibsted Grotesk';font-style:normal;font-display:swap;font-weight:400 900;src:url(/fonts/schibsted-grotesk-latin-wght-normal.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'Schibsted Grotesk';font-style:normal;font-display:swap;font-weight:400 900;src:url(/fonts/schibsted-grotesk-latin-ext-wght-normal.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+1E00-1E9F,U+20A0-20AB,U+20AD-20C0}</style>'''
h = h.replace('<link rel="preconnect" href="https://fonts.googleapis.com">', '')
# fonte: trocar o link do Google pela fonte alojada no site
h = _re.sub(r'<link href="https://fonts\.googleapis\.com/css2[^>]*>', _FF, h, count=1)
h = h.replace('"Plus Jakarta Sans"', '"Schibsted Grotesk"').replace('Plus Jakarta Sans', '"Schibsted Grotesk"')
h = _re.sub(r'(?<![\w-])Inter(?=\s*,)', '"Schibsted Grotesk"', h)
h = _re.sub(r'(?<![\w-])Montserrat(?=\s*,)', '"Schibsted Grotesk"', h)

_RD = r'''
<style>
html:root{--navy:#0A2142;--navy2:#12305C;--orange:#F0921C;
 --bg:light-dark(#F4F7FB,#0B1220);--card:light-dark(#FFFFFF,#121B2C);--card2:light-dark(#F8FAFD,#0F1828);
 --ink:light-dark(#0B1B33,#E8EEF7);--mute:light-dark(#56657C,#9AA8BD);--line:light-dark(#E2E8F0,#22304A);--soft:light-dark(#EEF3F9,#1A2538);
 --blue:light-dark(#1E4E8C,#9DBCE8);--ok:light-dark(#1F7A55,#7CC4A3);--warn:light-dark(#A86A10,#E8B062);--danger:light-dark(#B4443A,#E8908A);
 --prog:light-dark(#0A2142,#9DBCE8);--hi:light-dark(#FDF1E2,#3A2A12);--hiText:light-dark(#8A4A00,#F7B04F);
 --sh:0 1px 2px light-dark(#0A21420d,#0006),0 14px 30px -20px light-dark(#0A214238,#000a)}
body{font-family:'Schibsted Grotesk',system-ui,-apple-system,'Segoe UI',sans-serif;-webkit-font-smoothing:antialiased;letter-spacing:-.005em}
h1,h2,h3,.h1,.h2,.h3{letter-spacing:-.025em}
.side{background:light-dark(#0A2142,#0A1222)!important;border-right:1px solid light-dark(transparent,#22304A)!important}
.btn{background:var(--navy);border-radius:999px}
.btn.gh{border-radius:999px}
.btn.or{border-radius:999px}
.card{border-radius:18px;border:1px solid var(--line)}
.hero2,.nx{background:#0A2142!important}
.lhero{background:radial-gradient(700px 420px at 90% 10%,#F0921C22,transparent 60%),#0A2142!important}
.cover{background:#0A2142}
.rs.cur .node{color:#0A2142}
.btn.or{color:#0A2142!important}
:root[data-eff=dark] .btn:not(.gh):not(.or){background:#1E3A66}
.in,.sel,select.in,textarea.in{border-radius:12px}
.in:focus,.sel:focus,textarea.in:focus{border-color:var(--navy);box-shadow:0 0 0 4px light-dark(#E8F0FA,#1A2538);outline:0}
</style>
</head>'''
R('</style>\n</head>', '</style>' + _RD)
# capas dos módulos: azul-marinho da marca (alternativos num azul um pouco mais claro)
R("const COV=['#1F3A5F','#1F3A5F','#1F3A5F','#1F3A5F','#1F3A5F','#1F3A5F','#1F3A5F','#3F6B5A','#2F5470','#2F5470','#2F5470']",
  "const COV=['#0A2142','#0A2142','#0A2142','#0A2142','#0A2142','#0A2142','#0A2142','#12305C','#1B3F73','#1B3F73','#1B3F73']")
R("const AVC=['#1F3A5F','#3F6B5A','#8A5A2B','#5B6B82','#7A4A3A','#2F5470'];","const AVC=['#0A2142','#1B3F73','#B8650A','#56657C','#12305C','#2E5A8F'];")
# ecrã de entrada: estudar fora, não só Portugal
R('<span class="pill"><i></i>Plataforma de candidaturas · Portugal, Espanha, França e Canadá</span>','<span class="pill"><i></i>Curso online · Portugal, Espanha, França e Canadá</span>')
R('<h1>Do primeiro documento à <span>chegada</span> a Portugal.</h1>','<h1>Do primeiro documento ao primeiro dia de aulas.</h1>')
R('<p>Aulas por país, materiais para cada passo e um agente que organiza a tua candidatura até à submissão.</p>','<p>Aulas curtas por destino, um material pronto a usar em cada passo e um assistente que organiza a tua candidatura até à submissão.</p>')
