# Marcação: login real, perfil, notificações, ecrã de arranque, CSS novo

# Login com contas reais
RF('<form class="lcard" id="loginForm">', '</form>', r'''<form class="lcard" id="loginForm" novalidate>
      <h2 id="lgT">Entrar na plataforma</h2>
      <p class="sub" id="lgS">Usa o e-mail com que criaste a tua conta.</p>
      <div class="seg" role="group" aria-label="Entrar ou criar conta" id="lgSeg"><button type="button" data-lm="in" aria-pressed="true">Entrar</button><button type="button" data-lm="up" aria-pressed="false">Criar conta</button></div>
      <div id="lgUp" hidden>
        <label class="lbl" for="lgName">Nome completo</label>
        <input class="in" id="lgName" autocomplete="name" maxlength="80">
        <label class="lbl" for="lgCty">País onde vives</label>
        <select class="in" id="lgCty"><option>Moçambique</option><option>Angola</option><option>Brasil</option><option>Portugal</option><option>Outro</option></select>
      </div>
      <div id="lgMail"><label class="lbl" for="email">E-mail</label>
      <input class="in" id="email" type="email" autocomplete="email" required></div>
      <div id="lgPw"><label class="lbl" for="pass">Palavra-passe</label>
      <input class="in" id="pass" type="password" autocomplete="current-password" minlength="8"></div>
      <p class="lerr" id="lgErr" role="alert" hidden></p>
      <p class="lok" id="lgOk" role="status" hidden></p>
      <button class="btn or full" type="submit" id="lgGo">Entrar</button>
      <p class="fine" id="lgF"><button type="button" class="lnk" data-lm="reset" style="padding:0">Esqueci-me da palavra-passe</button></p>
      <p class="fine" style="margin-top:6px"><button type="button" class="lnk" data-legal="termos" style="padding:0">Termos</button> · <button type="button" class="lnk" data-legal="privacidade">Privacidade</button> · <button type="button" class="lnk" data-legal="reembolsos">Reembolsos</button></p>
    ''')
R('Plataforma de candidaturas · Portugal, Espanha e França', 'Plataforma de candidaturas · Portugal, Espanha, França e Canadá')
R('<div class="big num">14/40</div>', '<div class="big num">14/67</div>')

# Perfil no menu
R('<span class="av" style="background:#1D5A9E">AM</span><span><b>Ana Machava</b><span id="meOrig">Moçambique</span></span>',
  '<span class="av" id="meAv" style="background:#1D5A9E"></span><span><b id="meName"></b><span id="meOrig"></span></span>')
R('<span class="av" style="background:#F0921C;color:#0A2142">ED</span><span><b>Edson</b><span>Administrador</span></span>',
  '<span class="av" id="adAv" style="background:#F0921C;color:#0A2142"></span><span><b id="adName"></b><span>Administrador</span></span>')

# Notificações geradas a partir dos dados
R('<div class="pop"><h4>Notificações</h4><p>O agente reviu a tua carta de motivação<small>Há 2 horas</small></p><p>Nova aula disponível: PT-LIC-3.5<small>Ontem</small></p><p>Prazo a aproximar-se: taxa de candidatura<small>Exemplo</small></p></div>',
  '<div class="pop" id="popA"><h4>Notificações</h4></div>')
R('<div class="pop"><h4>Notificações</h4><p>Nova venda: Dossiê Pronto · Angola<small>Há 12 min</small></p><p>3 alunos pediram revisão de carta<small>Hoje</small></p><p>Pagamento pendente por confirmar<small>Exemplo</small></p></div>',
  '<div class="pop" id="popB"><h4>Notificações</h4></div>')

# Upload: aviso de limite
R('<div>MP4 ou WebM<br><input id="upVid" type="file" accept="video/*"></div>',
  '<div>MP4 até 50 MB<br><input id="upVid" type="file" accept="video/mp4,video/webm"></div>')

# Ecrã de arranque + biblioteca Supabase
R('<script>\n{\nconst $=id=>document.getElementById(id);',
  '''<div class="boot" id="boot" aria-live="polite"><div class="spin"></div><span>A abrir a plataforma…</span></div>
<script src="/supabase.js"></script>
<script>
{
const $=id=>document.getElementById(id);''')

CSS = r'''
<style>
.boot{position:fixed;inset:0;z-index:200;display:grid;place-content:center;justify-items:center;gap:14px;background:var(--bg);color:var(--mute);font-size:14px;transition:opacity .3s}
.boot.off{opacity:0;pointer-events:none}
.lerr{margin:12px 0 0;padding:10px 12px;border-radius:10px;font-size:14px;background:color-mix(in srgb,var(--danger) 10%,transparent);color:var(--danger)}
.lok{margin:12px 0 0;padding:10px 12px;border-radius:10px;font-size:14px;background:color-mix(in srgb,var(--ok) 12%,transparent);color:var(--ok)}
.player.vreal{display:block;background:#000}
.player.vreal::before{display:none}
.player.vreal video{position:absolute;inset:0;width:100%;height:100%;background:#000;outline:none}
.player.vreal .prot{top:14px;right:14px;pointer-events:none}
.player.vreal .wm{z-index:2}
.novid{position:absolute;inset:0;display:grid;place-content:center;justify-items:center;gap:8px;text-align:center;padding:24px;color:#C9D5E6;background:radial-gradient(400px 200px at 80% 10%,#1D5A9E99,transparent),linear-gradient(160deg,#0F2F57,#050d1a)}
.novid b{color:#fff;font:600 18px "Plus Jakarta Sans",sans-serif}
.novid span{max-width:42ch;font-size:14px}
.vstat{display:inline-flex;gap:6px;align-items:center}
.upl2{position:relative;overflow:hidden}
.upl2 input{position:absolute;inset:0;opacity:0;cursor:pointer}
.pi{display:grid;gap:10px;padding:16px;border-radius:12px;background:var(--card2);border:1px solid var(--line)}
.pi code{font:600 18px ui-monospace,monospace;letter-spacing:.06em}
.ta{min-height:80px;resize:vertical}
.rowf{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;padding:14px 20px}
.rowf label{display:grid;gap:6px;font-size:13px;color:var(--mute)}
.empty2{padding:28px 20px;text-align:center;color:var(--mute)}
.ord{display:flex;gap:12px;align-items:center;padding:12px 20px;border-bottom:1px solid var(--line);flex-wrap:wrap}
.ord:last-child{border-bottom:0}
</style>
</head>'''
R('</head>', CSS)
R(".lok{margin:12px", ".bnrs{display:grid;gap:12px}\n.lok{margin:12px")
