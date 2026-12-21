# Paleta "pedra quente" (escolhida pelo Edson): uma só regra de cor para toda a plataforma
R("const AVC=['#1D5A9E','#0F2F57','#127A50','#9A5200','#6B4FA0','#2C7A8C','#B4443A'];",
  "const AVC=['#1F3A5F','#3F6B5A','#8A5A2B','#5B6B82','#7A4A3A','#2F5470'];")
RF("const COV=[", ";\nlet MODS=[]", "const COV=['#1F3A5F','#1F3A5F','#1F3A5F','#1F3A5F','#1F3A5F','#1F3A5F','#1F3A5F','#3F6B5A','#2F5470','#2F5470','#2F5470']")

PAL = r'''
<style>
html:root{--navy:#1F3A5F;--navy2:#2A4A73;--orange:#F0921C;
 --bg:light-dark(#F2EFEA,#14120F);--card:light-dark(#FBFAF7,#1D1A16);--card2:light-dark(#F6F3EE,#191714);
 --ink:light-dark(#1F2B3A,#EFEAE2);--mute:light-dark(#6E6A63,#A39C90);--line:light-dark(#E2DDD4,#2E2A24);--soft:light-dark(#ECE7DE,#26221C);
 --blue:light-dark(#2C5A8A,#9DBCDD);--ok:light-dark(#3F6B5A,#86BBA4);--warn:light-dark(#A86A10,#E8B062);--danger:light-dark(#B4443A,#E8908A);
 --prog:light-dark(#1F3A5F,#9DBCDD);--hi:light-dark(#F7E3C6,#3A2C17);--hiText:light-dark(#7A4A0A,#F7B04F);
 --sh:0 1px 2px light-dark(#1F2B3A0f,#0006),0 12px 28px -18px light-dark(#1F2B3A33,#000a)}
body{background:var(--bg);color:var(--ink)}
.side{background:light-dark(#1F3A5F,#1A1814)!important;border-right:1px solid light-dark(transparent,#2E2A24)!important}
.nav button[aria-current=page]{background:#ffffff1a}
.btn{background:var(--navy)}
.btn.or{background:#F0921C!important;color:#1F2B3A!important;box-shadow:none!important}
.btn.or:hover{background:#E4850F!important}
.btn.gh{background:var(--card);border-color:var(--line);color:var(--ink);box-shadow:none}
.tag.gr{background:var(--soft);color:var(--mute)}
.tag.or{background:var(--hi);color:var(--hiText)}
.bar{background:var(--soft)}.bar i{background:var(--prog)}.bar.or i{background:#F0921C}
.card{box-shadow:var(--sh)}
.bnr,.bnr.ann{background:var(--card)!important;border:1px solid var(--line)!important}
.bnr .bic,.bnr.ann .bic{background:var(--soft)!important;color:var(--ink)!important}
.hero2{background:#1F3A5F!important}
.nx{background:#1F3A5F!important;box-shadow:none}
.nx.warn{background:#6B4420!important}
.nxp .bar{background:#ffffff26}
.cover{background-image:none}
.rs.done .node{background:var(--ok)!important;border-color:var(--ok)!important;color:#fff}
.rs.done:not(:last-child)::before{background:var(--ok)!important}
.rs.cur .node{color:#1F2B3A}
.rli.nx2{background:var(--hi)}.rli.nx2 .ck2{border-color:#F0921C;color:#C46F06}
.rh:hover,.rli:hover:not(:disabled){background:var(--soft)}
.tri{background:var(--card);box-shadow:none}
.tabs button[aria-selected=true]{border-color:#F0921C}
.lhero{background:radial-gradient(700px 420px at 90% 10%,#F0921C1f,transparent 60%),#1F3A5F!important}
.seg{background:var(--soft)}
.in,.sel,select.in,textarea.in{background:var(--card);border-color:var(--line)}
.tabbar{background:color-mix(in srgb,var(--card) 90%,transparent)}
.tabbar button[aria-current=page] .ti{background:var(--hi)!important;color:var(--hiText)!important}
.tbar{background:color-mix(in srgb,var(--bg) 86%,transparent)}
.chap button[aria-current=true]{background:var(--hi)}
.sheet-p .si[aria-current=page]{background:var(--hi);border-color:#F0921C66}
.sheet-p .si svg{color:var(--navy)}
:root[data-eff=dark] .sheet-p .si svg{color:var(--blue)}
:root[data-eff=dark] .btn:not(.gh):not(.or){background:#2A4A73}
@media(max-width:760px){.tabs button[aria-selected=true]{background:var(--navy)}}
</style>
</head>'''
R('</style>\n</head>', '</style>'+PAL)
