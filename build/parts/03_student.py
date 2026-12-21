# Área do aluno com dados reais
R('<h1>Bom dia, Ana</h1><p>${esc(S.prof.level)} · ${esc(S.prof.dest)} · ${esc(S.prof.origin)} · plano ${esc(S.plan)} <button',
  '<h1>${greet()}, ${esc(first())}</h1><p>${esc(S.prof.level)} · ${esc(S.prof.dest)} · ${esc(S.prof.origin)} · ${S.plan?\'plano \'+esc(S.plan):\'sem plano ativo\'} <button')
R("""<div class="v" style="font-size:17px;margin-top:8px">Taxa de candidatura</div><span class="tag wa"><i></i>Por fazer</span>""",
  """${nextStep()}""")
R("""${[['Documentos legalizados','ok','Concluído'],['Declaração de estudante internacional','wa','Em revisão'],['Carta de motivação','wa','Em revisão'],['Taxa de candidatura','','Por fazer'],['Submissão na FEP','','Por fazer']].map(""",
  """${[...S.docs.slice(0,4).map(d=>[d.name,d.st==='ok'?'ok':d.st==='none'?'':'wa',DST[d.st][0]]),['Candidatura submetida',S.chk.c3==='ok'?'ok':'',S.chk.c3==='ok'?'Concluído':'Por fazer']].map(""")
R('<p class="sm muted" style="margin:0 20px 16px">Datas de exemplo.</p>', '')

# Leitor real
RF('<div class="player${S.pl.on?\' on\':\'\'}" id="player">', '\n <div class="card"><div class="tabs" role="tablist">',
   r'''<div class="player vreal" id="player">${LES[c]?.video?`<video id="vid" playsinline controls controlslist="nodownload noremoteplayback" disablepictureinpicture disableremoteplayback preload="metadata" data-code="${esc(c)}"></video>${S.prot.wm?`<span class="wm" id="wm">${esc(S.email)} · CloseStone</span>`:''}`:`<div class="novid">${ic('play',30)}<b>Vídeo em preparação</b><span>O vídeo desta aula vai aparecer aqui. Entretanto, usa o material e o resumo da aula.</span></div>`}<span class="prot">${ic('lock',12)} Streaming protegido · sem download</span></div>''')
R("""<p style="margin:0">Nesta aula vês, passo a passo, ${esc(t.toLowerCase())}. No fim, usa o material da aula para aplicar ao teu caso antes de passares à aula seguinte.</p>""",
  """${LES[c]?.summary?`<p style="margin:0;white-space:pre-line">${esc(LES[c].summary)}</p>`:`<p style="margin:0">Nesta aula vês, passo a passo, ${esc(t.toLowerCase())}. No fim, usa o material da aula para aplicar ao teu caso antes de passares à aula seguinte.</p>`}""")
R("""· verificado em dez. 2026</div></div><button type="button" class="btn gh sm" data-dl>${ic('dl',15)} Baixar</button></div>""",
  """· ${LES[c]?.mat?'pronto a baixar':'em preparação'}</div></div>${LES[c]?.mat?`<button type="button" class="btn gh sm" data-dl="${esc(c)}">${ic('dl',15)} Baixar</button>`:'<span class="tag gr">Em breve</span>'}</div>""")
R("""${u?`<button type="button" class="btn gh sm" data-dl>${ic('dl',15)} Baixar</button>`:""",
  """${u?(LES[x.l[0]]?.mat?`<button type="button" class="btn gh sm" data-dl="${esc(x.l[0])}">${ic('dl',15)} Baixar</button>`:'<span class="sm muted">Em preparação</span>'):""")

# Dossiê
R("""if(!S.msgs.length)S.msgs=[['bot','Olá Ana. Comparei os teus documentos com o edital da FEP para Economia. Falta legalizar a declaração de estudante internacional, e a carta de motivação ainda não explica porque escolheste o Porto.']];""",
  """if(!S.msgs.length)S.msgs=[['bot','Olá '+first()+'. Sou o agente CloseStone. Pergunta-me sobre documentos, prazos, carta de motivação ou visto. Carrega os teus documentos acima e eu faço a pré-verificação de cada um.']];""")
R('<p>Economia · FEP, Universidade do Porto · licenciatura 2027/28</p>', '<p>${esc(S.prof.level)} · ${esc(S.prof.dest)} · início ${esc(S.prof.start)}</p>')
R('<p class="sm muted" style="margin:0">Protótipo: as respostas do agente são exemplos.</p>',
  '<p class="sm muted" style="margin:0">O agente dá indicações automáticas. Confirma sempre prazos e requisitos nas fontes oficiais; a equipa CloseStone verifica cada documento.</p>')
R("const ms=$('msgs');if(ms)ms.scrollTop=ms.scrollHeight;", "mountVideo();const ms=$('msgs');if(ms)ms.scrollTop=ms.scrollHeight;")

# Comunidade
R("const me=()=>S.mem.find(m=>m.name==='Ana Machava');", "const me=()=>S.meC||{role:'Aluno',sus:false};")
RF("function comInit(){", "\nconst me=", "function comInit(){if(!S.cg){S.cg=[];S.posts=[];S.partners=[];S.sess=[];S.mem=[];S.cset={post:true,approve:false,links:false};S.rules='';S.cgSel=null;S.ct='mod';S.openR=[];S.remind=[]}}\n")
R('<form class="comp" id="postForm"><span class="av" style="background:#1D5A9E">AM</span>', '<form class="comp" id="postForm"><span class="av" style="background:${avc(S.name||\'?\')}">${ini(S.name||\'?\')}</span>')
R("""<p>${fmt(S.cg.reduce((a,g)=>a+(g.on?g.m:0),0))} membros em ${gs.length} grupos · conteúdo de exemplo</p>""",
  """<p>${fmt(S.posts.filter(p=>!p.hidden).length)} publicações em ${gs.length} grupos</p>""")
R("""<span><b>${esc(g.name)}</b><span class="sm muted">${g.m} membros</span></span>""", """<span><b>${esc(g.name)}</b><span class="sm muted">${g.m} ${g.m===1?'publicação':'publicações'}</span></span>""")
R("""<span class="tag gr">${sel.m} membros</span>""", """<span class="tag gr">${sel.m} ${sel.m===1?'publicação':'publicações'}</span>""")
R('<p class="sm muted" style="margin:0;padding:0 20px 14px">Parceiros de exemplo.</p>', '')
R("""<span class="sm muted">${esc(p.ago)}${p.pin?' · fixada':''}""", """<span class="sm muted">${esc(ago(p.t))}${p.pin?' · fixada':''}""")

# Conquistas: sequência real
R("""const days=['S','T','Q','Q','S','S','D'],on=[1,1,1,1,1,0,0];""", """const days=['S','T','Q','Q','S','S','D'],on=weekOn(),streak=streakDays();""")
R("""<span class="tag or"><i></i>4 dias seguidos</span>""", """<span class="tag ${streak?'or':'gr'}"><i></i>${streak} ${streak===1?'dia seguido':'dias seguidos'}</span>""")
R("""Estuda um pouco todos os dias para chegares ao prazo com folga. Dados de exemplo.""", """Estuda um pouco todos os dias para chegares ao prazo com folga.""")

# Onboarding e teste rápido guardam na base de dados
R("""if(n>0&&ob===OBS.length-1){S.prof=obd;S.onb=true;""", """if(n>0&&ob===OBS.length-1){S.prof=obd;S.onb=true;saveProf();""")
R("""else if(d.qz){S.qa={...(S.qa||{}),[d.qz]:+d.i};const q=QZ[d.qz]||QZ.M0;""", """else if(d.qz){S.qa={...(S.qa||{}),[d.qz]:+d.i};const q=QZ[d.qz]||QZ.M0;saveQuiz(d.qz,+d.i===q[2]);""")
R("""else if(d.mini!==undefined){S.mini=!S.mini;""", """else if(d.mini!==undefined){S.mini=!S.mini;saveState();""")
R("""$('onb').addEventListener('click',e=>{if(e.target.id==='onb'&&S.onb)$('onb').classList.remove('on')});""",
  """$('onb').addEventListener('click',e=>{if(e.target.id==='onb'&&S.onb)$('onb').classList.remove('on')});""")

# Certificado
R("""<small>Certificado de conclusão</small><h2>Ana Machava</h2>""", """<small>Certificado de conclusão</small><h2>${esc(S.name)}</h2>""")
R("""<span>CS-${String(2700+s.t)}-AM<br><small>Código de verificação</small></span>""", """<span>CS-${(S.uid||'').slice(0,8).toUpperCase()}<br><small>Código de verificação</small></span>""")

# Planos
R("""<p class="sm muted" style="margin:0">Preços de referência para testar · pagamentos simulados no protótipo · <button""",
  """<p class="sm muted" style="margin:0">O acesso fica ativo assim que confirmamos o teu pagamento, normalmente no mesmo dia · <button""")
R("""const btn=(pl,i)=>{if(i===cur)""", """const btn=(pl,i)=>{if(i===cur&&S.exp)""")
R("""${i===cur?`<span class="tag ok" style="margin:8px 0 0"><i></i>O teu plano · até ${dd(S.exp)}</span>`""",
  """${i===cur&&S.exp?`<span class="tag ${S.exp>Date.now()?'ok':'wa'}" style="margin:8px 0 0"><i></i>${S.exp>Date.now()?'O teu plano · até':'Terminou a'} ${dd(S.exp)}</span>`""")
R("""${S.member?`<span class="tag ok"><i></i>Ativo</span>`""", """${S.member?`<span class="tag ok"><i></i>Ativo até ${dd(S.memberUntil)}</span>`""")
R("""data-kind="${cur>=0?'upgrade':'new'}" style="width:100%">Subir por ${CURF[c](df)}""", """data-kind="${cur>=0?'upgrade':'new'}" style="width:100%">${cur>=0?'Subir por '+CURF[c](df):'Escolher este plano'}""")
# Sem certificado na plataforma
R("${badges()}\n${certCard()}`}", "${badges()}`}")
