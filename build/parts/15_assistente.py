# Assistente IA (plano, estratégia, CV e carta) e plano "Método + Assistente IA"

# --- plano novo: mesmo acesso às aulas que o Método (rank 1), mais o assistente
R("function planRank(p){return PLANS.indexOf(p)}",
  "const AI_PLAN='Método + Assistente IA';const ALLP=['Primeiro Passo','Método CloseStone',AI_PLAN,'Dossiê Pronto','Consultoria Premium'];\nfunction planRank(p){return p===AI_PLAN?1:PLANS.indexOf(p)}")
R("const hasAgent=()=>myRank()>=2;",
  "const hasAgent=()=>myRank()>=2;const hasAssist=()=>!!S.isAdmin||((S.plan===AI_PLAN||myRank()>=2)&&(!S.exp||S.exp>Date.now()));")
R("prices:{'Primeiro Passo':499,'Método CloseStone':1990,'Dossiê Pronto':4490}",
  "prices:{'Primeiro Passo':499,'Método CloseStone':1990,'Método + Assistente IA':2990,'Dossiê Pronto':4490}")
R("AO:{'Primeiro Passo':6900,'Método CloseStone':26900,'Dossiê Pronto':59900},BR:{'Primeiro Passo':147,'Método CloseStone':297,'Dossiê Pronto':597}",
  "AO:{'Primeiro Passo':6900,'Método CloseStone':26900,'Método + Assistente IA':39900,'Dossiê Pronto':59900},BR:{'Primeiro Passo':147,'Método CloseStone':297,'Método + Assistente IA':447,'Dossiê Pronto':597}")
R("const PDESC={",
  "const FEAT2=[['Caminho Portugal: licenciatura, mestrado e doutoramento',1,1,1,1,1],['Ebook e material de cada aula',1,1,1,1,1],['Visto e chegada a Portugal',0,1,1,1,1],['Caminhos Espanha, França e Canadá',0,1,1,1,1],['Modelos editáveis e tracker de candidatura',0,1,1,1,1],['Comunidade e sessões ao vivo',0,1,1,1,1],['Assistente IA: plano, estratégia, CV e carta',0,0,1,1,1],['Agente de candidatura e verificação de documentos',0,0,0,1,1],['Grupo Veteranos e Vida em Portugal',0,0,0,1,1],['Consultor individual até à chegada',0,0,0,0,1]];\nconst PDESC={'Método + Assistente IA':'O Método completo e um assistente com IA que faz o teu plano, a estratégia, o CV e a carta.',")
# admin e comparação passam a mostrar o plano novo
R("PLANS.map(p=>`<option", "ALLP.map(p=>`<option", count=0)
R("PLANS.map(pl=>[pl,", "ALLP.map(pl=>[pl,")
R("${PLANS.map(p=>`<th>${p}</th>`).join('')}</tr></thead><tbody>${FEAT.map(", "${ALLP.map(p=>`<th>${p}</th>`).join('')}</tr></thead><tbody>${FEAT2.map(")

# --- página de planos com 4 cartões
RF("function vPlanos(){const c=cty(),cur=planRank(S.plan),main=PLANS.slice(0,3);", "\n <div class=\"card pl dark\">", r'''function vPlanos(){const c=cty(),ORD=p=>p===AI_PLAN?1.5:planRank(p),cur=S.plan?ORD(S.plan):-1,main=['Primeiro Passo','Método CloseStone',AI_PLAN,'Dossiê Pronto'];
 const btn=(pl,i)=>{const o=ORD(pl);if(o===cur&&S.exp)return`<button type="button" class="btn gh" data-co="${pl}" data-kind="renew" style="width:100%">Renovar com 50%</button>`;if(o<cur)return`<button type="button" class="btn gh" disabled style="width:100%">Incluído no teu plano</button>`;const df=price(pl,c)-(price(S.plan,c)||0);return`<button type="button" class="btn ${i===2?'or':''}" data-co="${pl}" data-kind="${cur>=0?'upgrade':'new'}" style="width:100%">${cur>=0?'Subir por '+CURF[c](df):'Escolher este plano'}</button>`};
 return`<div class="ph"><div><h1>Planos e preços</h1><p>Acesso por 12 meses. Renovas com 50% de desconto e sobes de plano pagando só a diferença.</p></div><div class="fchips" role="group" aria-label="País de pagamento">${[['MZ','Moçambique'],['AO','Angola'],['BR','Brasil']].map(([k,l])=>`<button type="button" data-cty="${k}" aria-pressed="${c===k}">${l}</button>`).join('')}</div></div>
<div class="plg">${main.map((pl,i)=>{const o=ORD(pl),pv=price(pl,c);return`<div class="card pl ${i===2?'hot':''} ${o===cur?'curp':''}">${i===2?'<span class="ribbon">Novo · com IA</span>':''}<h3>${pl}</h3><p class="sm muted" style="min-height:42px;margin:6px 0 14px">${PDESC[pl]}</p><div class="pp num">${pv!=null?CURF[c](pv):'—'}<span class="sm muted"> / ano</span></div>${o===cur&&S.exp?`<span class="tag ${S.exp>Date.now()?'ok':'wa'}" style="margin:8px 0 0"><i></i>${S.exp>Date.now()?'O teu plano · até':'Terminou a'} ${dd(S.exp)}</span>`:'<span style="display:block;height:30px"></span>'}<ul class="fl">${FEAT2.filter(f=>f[i+1]&&(i===0||!f[i])).slice(0,4).map(f=>`<li>${ic('check',15)}${f[0]}</li>`).join('')}${i?`<li class="muted">${ic('check',15)}Tudo do ${main[i-1]}</li>`:''}</ul>${btn(pl,i)}</div>`}).join('')}''')

# --- navegação
R("['dossie','Dossiê Pronto','spark'],", "['assist','Assistente IA','wand'],['dossie','Dossiê Pronto','spark'],")
R("S.sTab==='conta'?vConta():vDossie()", "S.sTab==='conta'?vConta():S.sTab==='assist'?vAssist():vDossie()")
R("const ag=hasAgent();return{main:[['painel','Início','home'],['aulas','Aulas','play'],ag?['dossie','Dossiê','spark']:['materiais','Materiais','file'],['comunidade','Comunidade','users']],more:[ag?['materiais','Materiais','file']:['dossie','Dossiê','spark'],['planos','Planos','card'],['conta','Conta','user']]",
  "return{main:[['painel','Início','home'],['aulas','Aulas','play'],['assist','Assistente','wand'],['comunidade','Comunidade','users']],more:[['materiais','Materiais','file'],['dossie','Dossiê','spark'],['planos','Planos','card'],['conta','Conta','user']]")
R("const P={", "const P={wand:'<path d=\"M15 4V2M15 16v-2M8 9h2M20 9h2M17.8 11.8 19 13M17.8 6.2 19 5\"/><path d=\"m3 21 9-9\"/><path d=\"M12.2 6.2 11 5\"/>',")

ASJS = r'''
/* ---------- Assistente IA ---------- */
const AST=[['perfil','O teu perfil'],['plano','Plano'],['estrategia','Estratégia'],['cv','CV'],['carta','Carta']];
const ASK={plano:'plan',estrategia:'strategy',cv:'cv',carta:'letter'};
function asSt(){if(!S.as)S.as={tab:'perfil',docs:{},loaded:false,busy:null,dirty:{}};return S.as}
async function loadAs(){const A=asSt();if(A.loaded||A.loading)return;A.loading=true;
 try{const{data,error}=await sb.from('assistant_docs').select('kind,content').eq('user_id',S.uid);if(error)throw error;(data||[]).forEach(r=>{A.docs[r.kind]=r.content});if(A.docs.plan&&A.tab==='perfil')A.tab='plano'}catch(e){console.warn(e)}
 A.loaded=true;A.loading=false;if(S.sTab==='assist')renderAluno()}
function asClean(html){const t=document.createElement('template');t.innerHTML=String(html||'');t.content.querySelectorAll('script,style,iframe,object,embed,link,meta').forEach(n=>n.remove());t.content.querySelectorAll('*').forEach(n=>{[...n.attributes].forEach(a=>{if(/^on/i.test(a.name)||/javascript:/i.test(a.value))n.removeAttribute(a.name)})});return t.innerHTML}
const asL=a=>Array.isArray(a)?a:[];
const asUl=(a,cls='')=>asL(a).length?`<ul class="asul ${cls}">${asL(a).map(x=>`<li>${esc(String(x))}</li>`).join('')}</ul>`:'';
function asIntake(){const A=asSt(),p=S.prof||{};return Object.assign({nome:S.name||'',pais:p.origin||'',nivel:p.level||'',destino:p.dest||'',inicio:p.term||p.start||''},A.docs.intake||{})}
function asField(k,l,v,o={}){const id='asf-'+k;if(o.opts)return`<div class="asfi ${o.wide?'w':''}"><label class="lbl" for="${id}">${l}</label><select class="in" id="${id}" name="${k}">${o.opts.map(x=>`<option ${x===v?'selected':''}>${esc(x)}</option>`).join('')}</select></div>`;
 if(o.area)return`<div class="asfi w"><label class="lbl" for="${id}">${l}</label><textarea class="in" id="${id}" name="${k}" rows="${o.rows||3}" placeholder="${esc(o.ph||'')}">${esc(v||'')}</textarea></div>`;
 return`<div class="asfi ${o.wide?'w':''}"><label class="lbl" for="${id}">${l}</label><input class="in" id="${id}" name="${k}" value="${esc(v||'')}" placeholder="${esc(o.ph||'')}"></div>`}
function asBusy(kind){const M={plan:['A criar o teu plano','O assistente está a analisar o teu perfil e a montar o calendário até ao início das aulas.'],strategy:['A preparar a tua estratégia','A escolher opções ambiciosas, realistas e seguras para o teu perfil.'],cv:['A escrever o teu CV','A organizar a tua formação e experiência no formato europeu.'],letter:['A escrever a tua carta','A ligar o teu percurso ao curso e à instituição que escolheste.']}[kind];
 return`<div class="card asbusy"><span class="asspin"></span><div><b>${M[0]}…</b><p class="sm muted">${M[1]} Pode demorar até um minuto.</p></div></div>`}
function asEmpty(t,d,btn){return`<div class="card asempty"><span class="asic">${ic('wand',22)}</span><h2>${t}</h2><p class="muted">${d}</p>${btn||''}</div>`}
function vAssist(){const A=asSt();
 const head=`<div class="ph"><div><h1>Assistente CloseStone</h1><p>O teu consultor com IA: plano personalizado, estratégia de candidatura, CV e carta, feitos a partir do teu perfil.</p></div>${demoSel()}</div>`;
 if(!hasAssist())return head+lockBox('Desbloqueia o Assistente IA',AI_PLAN)+`<div class="g2">${[['Plano personalizado','Destino recomendado, calendário mês a mês até ao início das aulas e o que fazer esta semana.'],['Estratégia de candidatura','Opções ambiciosas, realistas e seguras, bolsas a explorar e como te destacares.'],['CV no formato europeu','O teu CV escrito e organizado, pronto a editar e a guardar em PDF.'],['Carta de motivação','Uma carta pessoal para cada universidade, estágio ou emprego, em minutos.']].map(([a,b])=>`<div class="card cp"><span style="color:var(--orange)">${ic('wand',20)}</span><h3 style="margin:10px 0 6px">${a}</h3><p class="sm muted" style="margin:0">${b}</p></div>`).join('')}</div>`;
 if(!A.loaded){loadAs();return head+`<div class="card asbusy"><span class="asspin"></span><div><b>A abrir o assistente…</b></div></div>`}
 const done={perfil:!!A.docs.intake,plano:!!A.docs.plan,estrategia:!!A.docs.strategy,cv:!!A.docs.cv,carta:!!A.docs.letter};
 const tabs=`<div class="astabs" role="tablist" aria-label="Passos do assistente">${AST.map(([k,t],i)=>`<button type="button" role="tab" data-ast="${k}" aria-selected="${A.tab===k}"><span class="n ${done[k]?'ok':''}">${done[k]?ic('check',13):i+1}</span><span class="t">${t}</span></button>`).join('')}</div>`;
 const b=A.tab==='perfil'?asPerfil():A.tab==='plano'?asPlano():A.tab==='estrategia'?asEstr():A.tab==='cv'?asCv():asCarta();
 return head+tabs+b}
function asPerfil(){const v=asIntake(),A=asSt();
 return`<form class="card asform" id="asForm"><div class="ch"><div><h2>O teu perfil</h2><span class="sm muted">Quanto mais completo, mais certeiro fica o teu plano. Nada aqui é partilhado fora da CloseStone.</span></div></div><div class="asgrid">
 ${asField('nome','Nome completo',v.nome)}${asField('pais','País de origem',v.pais)}${asField('cidade','Cidade onde vives',v.cidade)}
 ${asField('nivel','O que queres estudar',v.nivel,{opts:['Licenciatura','Mestrado','Doutoramento','Ensino técnico','Intercâmbio','Estágio']})}
 ${asField('destino','Destino preferido',v.destino,{opts:['Portugal','Espanha','França','Canadá','Ainda não sei','Outro']})}
 ${asField('inicio','Quando queres começar',v.inicio,{ph:'Ex.: setembro de 2027'})}
 ${asField('area','Área ou curso pretendido',v.area,{wide:true,ph:'Ex.: Mestrado em Ciência de Dados, Engenharia Civil, Medicina'})}
 ${asField('formacao','A tua formação atual',v.formacao,{area:true,ph:'Ex.: Licenciatura em Engenharia Informática na UEM, 2019–2023, projeto final sobre…'})}
 ${asField('media','Média ou notas',v.media,{ph:'Ex.: 15 valores, 3,4/4'})}${asField('linguas','Línguas e nível',v.linguas,{ph:'Ex.: Português nativo, Inglês B2'})}
 ${asField('bolsa','Precisas de bolsa?',v.bolsa,{opts:['Sim, é essencial','Seria uma grande ajuda','Não preciso']})}
 ${asField('experiencia','Experiência (trabalho, estágios, voluntariado, projetos)',v.experiencia,{area:true,ph:'Ex.: Analista de dados no Banco X (2023–hoje): relatórios semanais em Power BI…'})}
 ${asField('competencias','Competências',v.competencias,{wide:true,ph:'Ex.: Excel avançado, Python, liderança de equipas'})}
 ${asField('orcamento','Orçamento anual aproximado',v.orcamento,{ph:'Ex.: até 8 000 € por ano, com a família'})}${asField('email','E-mail para o CV',v.email||S.email||'')}${asField('telefone','Telefone para o CV',v.telefone||S.phone||'')}
 ${asField('objetivo','O teu objetivo de carreira',v.objetivo,{area:true,rows:2,ph:'Ex.: trabalhar em análise de risco num banco internacional'})}
 ${asField('notas','Mais alguma coisa importante?',v.notas,{area:true,rows:2,ph:'Ex.: tenho família em Lisboa, prefiro cidades mais baratas'})}
 </div><div class="asbar"><span class="sm muted">${A.docs.plan?'Ao gerar de novo, o teu plano e a estratégia são atualizados.':'Gera o plano e a estratégia em cerca de um minuto.'}</span><button type="submit" class="btn or" ${A.busy?'disabled':''}>${ic('wand',16)} ${A.docs.plan?'Atualizar o meu plano':'Gerar o meu plano'}</button></div></form>`}
function asTools(kind,printable){const A=asSt();return`<div class="astools"><button type="button" class="btn gh sm" data-asregen="${kind}" ${A.busy?'disabled':''}>${ic('wand',15)} Gerar de novo</button>${printable?`<button type="button" class="btn gh sm" data-ascopy="${kind}">Copiar texto</button><button type="button" class="btn sm" data-asprint="${kind}">${ic('dl',15)} Guardar em PDF</button>`:''}</div>`}
function asPlano(){const A=asSt(),p=A.docs.plan;if(A.busy==='plan')return asBusy('plan');
 if(!p)return asEmpty('Ainda não tens um plano','Preenche o teu perfil e o assistente cria um plano feito para ti.',`<button type="button" class="btn or" data-ast="perfil">Preencher o meu perfil</button>`);
 const d=p.destino||{};
 return`${asTools('plan',true)}<div id="asdoc-plan" class="asdocwrap"><section class="card ashero"><span class="asic">${ic('flag',20)}</span><div><span class="sm" style="color:var(--orange);font-weight:600">O teu plano</span><h2>${esc(p.titulo||'')}</h2><p>${esc(p.resumo||'')}</p></div></section>
 <div class="g2"><div class="card cp"><h3>Pontos fortes</h3>${asUl(p.pontos_fortes,'ok')}</div><div class="card cp"><h3>A reforçar</h3>${asUl(p.a_reforcar,'or')}</div></div>
 <div class="card cp"><h3>Destino recomendado: ${esc(d.principal||'')}</h3><p class="muted">${esc(d.porque||'')}</p>${asL(d.alternativas).length?`<div class="asalt">${asL(d.alternativas).map(a=>`<div><b>${esc(a.pais||'')}</b><span class="sm muted">${esc(a.porque||'')}</span></div>`).join('')}</div>`:''}</div>
 <div class="card cp"><h3>Esta semana</h3><div class="asweek">${asL(p.esta_semana).map((x,i)=>`<label><input type="checkbox" data-aswk="${i}" ${(A.docs.plan._wk||[])[i]?'checked':''}><span>${esc(String(x))}</span></label>`).join('')}</div></div>
 <div class="card cp"><h3>O teu calendário até ao início das aulas</h3><ol class="astime">${asL(p.calendario).map(c=>`<li><span class="when">${esc(c.quando||'')}</span><b>${esc(c.foco||'')}</b>${asUl(c.tarefas)}</li>`).join('')}</ol></div>
 <div class="g2"><div class="card cp"><h3>Orçamento</h3><p class="muted">${esc((p.orcamento||{}).nota||'')}</p>${asUl((p.orcamento||{}).itens)}</div><div class="card cp"><h3>Aulas recomendadas</h3>${asL(p.modulos).map(m=>`<div class="asmod"><span class="tag gr">${esc(m.codigo||'')}</span><span class="sm">${esc(m.porque||'')}</span></div>`).join('')}<button type="button" class="btn gh sm" data-st="aulas" style="margin-top:12px">Ir para as aulas</button></div></div>
 ${p.mensagem_final?`<div class="asquote">${esc(p.mensagem_final)}</div>`:''}</div>
 <div class="asnext"><span class="muted">Próximo passo</span><button type="button" class="btn or" data-ast="estrategia">Ver a estratégia de candidatura</button></div>`}
function asEstr(){const A=asSt(),s=A.docs.strategy;if(A.busy==='strategy')return asBusy('strategy');
 if(!s)return asEmpty('A tua estratégia de candidatura','Opções ambiciosas, realistas e seguras para o teu perfil, bolsas a explorar e como te destacares.',A.docs.intake?`<button type="button" class="btn or" data-asregen="strategy" ${A.busy?'disabled':''}>${ic('wand',16)} Gerar a minha estratégia</button>`:`<button type="button" class="btn or" data-ast="perfil">Preencher o meu perfil primeiro</button>`);
 const tone={Ambicioso:'t-amb',Realista:'t-rea',Seguro:'t-seg'};
 return`${asTools('strategy',true)}<div id="asdoc-strategy" class="asdocwrap"><section class="card ashero"><span class="asic">${ic('spark',20)}</span><div><span class="sm" style="color:var(--orange);font-weight:600">A tua estratégia</span><p style="margin-top:6px">${esc(s.abordagem||'')}</p></div></section>
 <div class="astiers">${asL(s.alvos).map(a=>`<div class="card astier ${tone[a.nivel]||''}"><span class="lvl">${esc(a.nivel||'')}</span>${asUl(a.opcoes)}<p class="sm muted">${esc(a.porque||'')}</p></div>`).join('')}</div>
 <div class="card cp"><h3>Documentos e como os preparar</h3><div class="asdocs">${asL(s.documentos).map(x=>`<div><b>${esc(x.documento||'')}</b><span class="sm muted">${esc(x.dica||'')}</span></div>`).join('')}</div></div>
 <div class="card cp"><h3>Bolsas a explorar</h3><div class="asdocs">${asL(s.bolsas).map(x=>`<div><b>${esc(x.nome||'')}</b><span class="sm muted">${esc(x.para_quem||'')}${x.onde_ver?' · Onde ver: '+esc(x.onde_ver):''}</span></div>`).join('')}</div></div>
 <div class="g2"><div class="card cp"><h3>Como te destacares</h3>${asUl(s.destacar,'ok')}</div><div class="card cp"><h3>Erros a evitar</h3>${asUl(s.erros_evitar,'or')}</div></div>
 <div class="card cp"><h3>Próximos passos</h3>${asUl(s.proximos_passos)}</div>
 ${s.aviso?`<p class="sm muted asnote">${ic('flag',13)} ${esc(s.aviso)}</p>`:''}</div>
 <div class="asnext"><span class="muted">Próximo passo</span><button type="button" class="btn or" data-ast="cv">Criar o meu CV</button></div>`}
function cvHtml(c){const ct=c.contacto||{};return`<div class="asdoc cvdoc"><header><h1>${esc(c.nome||'')}</h1><p class="ttl">${esc(c.titulo||'')}</p><p class="ct">${[ct.email,ct.telefone,ct.cidade].filter(Boolean).map(esc).join('  ·  ')}</p></header>
 ${c.resumo?`<h2>Perfil</h2><p>${esc(c.resumo)}</p>`:''}
 ${asL(c.formacao).length?`<h2>Formação</h2>${asL(c.formacao).map(f=>`<div class="it"><div class="r"><b>${esc(f.curso||'')}</b><span>${esc(f.periodo||'')}</span></div><div class="org">${esc(f.instituicao||'')}</div>${asUl(f.detalhes)}</div>`).join('')}`:''}
 ${asL(c.experiencia).length?`<h2>Experiência</h2>${asL(c.experiencia).map(f=>`<div class="it"><div class="r"><b>${esc(f.funcao||'')}</b><span>${esc(f.periodo||'')}</span></div><div class="org">${esc(f.entidade||'')}</div>${asUl(f.pontos)}</div>`).join('')}`:''}
 ${asL(c.competencias).length?`<h2>Competências</h2><p>${asL(c.competencias).map(esc).join(' · ')}</p>`:''}
 ${asL(c.linguas).length?`<h2>Línguas</h2><p>${asL(c.linguas).map(l=>esc((l.lingua||'')+(l.nivel?' — '+l.nivel:''))).join(' · ')}</p>`:''}
 ${asL(c.extras).length?`<h2>Outras informações</h2>${asUl(c.extras)}`:''}</div>`}
function letHtml(l){return`<div class="asdoc letdoc"><p class="who"><b>${esc(l.assinatura||S.name||'')}</b></p><p class="to">${esc(l.destinatario||'')}</p><p class="subj"><b>Assunto:</b> ${esc(l.assunto||'')}</p><p>${esc(l.saudacao||'Exmos. Senhores,')}</p>${asL(l.paragrafos).map(p=>`<p>${esc(String(p))}</p>`).join('')}<p>${esc(l.despedida||'Com os melhores cumprimentos,')}</p><p class="sig">${esc(l.assinatura||S.name||'')}</p></div>`}
function asDocBlock(kind){const A=asSt(),c=A.docs[kind];const html=c._html?asClean(c._html):(kind==='cv'?cvHtml(c):letHtml(c));
 return`${asTools(kind,true)}<div class="aspaper"><div class="aspeh"><span class="sm muted">${ic('file',14)} Podes editar o texto diretamente na folha.</span><button type="button" class="btn sm ${A.dirty[kind]?'or':'gh'}" data-assave="${kind}" ${A.dirty[kind]?'':'disabled'}>${A.dirty[kind]?'Guardar alterações':'Guardado'}</button></div><div id="asdoc-${kind}" class="aseditable" contenteditable="true" spellcheck="true" data-asedit="${kind}">${html}</div></div>${asL(c.dicas).length?`<div class="card cp"><h3>Dicas para melhorar</h3>${asUl(c.dicas,'or')}</div>`:''}`}
function asCv(){const A=asSt();if(A.busy==='cv')return asBusy('cv');const c=A.docs.cv;
 const form=`<form class="card asform" id="asCvForm"><div class="ch"><div><h2>${c?'Melhorar o teu CV':'Criar o teu CV'}</h2><span class="sm muted">O assistente usa o teu perfil. Se já tens um CV, cola-o aqui para ele o melhorar.</span></div></div><div class="asgrid">${asField('cv_atual','O teu CV atual ou mais detalhes (opcional)',(A.docs.cv||{})._src||'',{area:true,rows:5,ph:'Cola aqui o texto do teu CV, ou acrescenta cursos, certificados, prémios, projetos…'})}</div><div class="asbar"><span class="sm muted">O assistente nunca inventa factos: o que faltar aparece entre [parênteses retos].</span><button type="submit" class="btn or" ${A.busy||!A.docs.intake?'disabled':''}>${ic('wand',16)} ${c?'Gerar de novo':'Gerar o meu CV'}</button></div>${!A.docs.intake?'<p class="sm muted" style="padding:0 22px 18px">Preenche primeiro o teu perfil.</p>':''}</form>`;
 return (c?asDocBlock('cv'):'')+form}
function asCarta(){const A=asSt();if(A.busy==='letter')return asBusy('letter');const c=A.docs.letter,x=(c&&c._req)||{};
 const form=`<form class="card asform" id="asLetForm"><div class="ch"><div><h2>${c?'Nova carta':'Escrever uma carta'}</h2><span class="sm muted">Uma carta para cada universidade, programa, estágio ou emprego.</span></div></div><div class="asgrid">
 ${asField('tipo','Tipo de carta',x.tipo||'Carta de motivação',{opts:['Carta de motivação','Carta de apresentação']})}${asField('instituicao','Universidade ou empresa',x.instituicao||'',{ph:'Ex.: Universidade do Porto'})}
 ${asField('programa','Curso, programa ou posição',x.programa||'',{wide:true,ph:'Ex.: Mestrado em Ciência de Dados, ou Estágio em Análise Financeira'})}
 ${asField('pontos','O que queres destacar',x.pontos||'',{area:true,ph:'Ex.: o meu projeto final sobre previsão de vendas; quero especializar-me em risco de crédito'})}
 </div><div class="asbar"><span class="sm muted">Escreve uma carta por candidatura: personalizada convence mais.</span><button type="submit" class="btn or" ${A.busy||!A.docs.intake?'disabled':''}>${ic('wand',16)} Escrever a carta</button></div>${!A.docs.intake?'<p class="sm muted" style="padding:0 22px 18px">Preenche primeiro o teu perfil.</p>':''}</form>`;
 return (c?asDocBlock('letter'):'')+form}
async function asGen(kind,extra){const A=asSt();if(A.busy)return;A.busy=kind;if(S.sTab==='assist')renderAluno();
 try{const body={kind,intake:A.docs.intake||asIntake(),extra:extra||{}};if(kind==='strategy'&&A.docs.plan)body.planSummary=(A.docs.plan.titulo||'')+'. '+(A.docs.plan.resumo||'');
  const{data,error}=await sb.functions.invoke('assistant',{body});
  if(error){let m=error.message;try{const j=await error.context.json();m=j.error||m}catch(_){}throw new Error(m)}
  if(data&&data.error)throw new Error(data.error);
  const c=data.content||{};if(kind==='cv'&&extra&&extra.cv_atual)c._src=extra.cv_atual;if(kind==='letter')c._req=extra;
  A.docs[kind]=c;A.dirty[kind]=false;if(c._src||c._req)sb.from('assistant_docs').upsert({user_id:S.uid,kind,content:c,updated_at:new Date().toISOString()}).then(()=>{});
  toast({plan:'O teu plano está pronto.',strategy:'A tua estratégia está pronta.',cv:'O teu CV está pronto.',letter:'A tua carta está pronta.'}[kind]);
  A.busy=null;if(kind==='plan'){if(S.sTab==='assist'&&A.tab==='perfil')A.tab='plano';renderAluno();return asGen('strategy')}
 }catch(e){toast(cleanErr(e))}
 A.busy=null;if(S.sTab==='assist')renderAluno()}
async function asSaveIntake(f){const A=asSt(),o={};new FormData(f).forEach((v,k)=>{o[k]=String(v).trim().slice(0,2000)});A.docs.intake=o;
 try{const{error}=await sb.from('assistant_docs').upsert({user_id:S.uid,kind:'intake',content:o,updated_at:new Date().toISOString()});if(error)throw error}catch(e){toast(cleanErr(e));return false}return true}
async function asSaveDoc(kind){const A=asSt(),el=$('asdoc-'+kind);if(!el)return;const c=Object.assign({},A.docs[kind]||{},{_html:asClean(el.innerHTML)});
 try{const{error}=await sb.from('assistant_docs').upsert({user_id:S.uid,kind,content:c,updated_at:new Date().toISOString()});if(error)throw error;A.docs[kind]=c;A.dirty[kind]=false;toast('Alterações guardadas.');renderAluno()}catch(e){toast(cleanErr(e))}}
function asPrint(kind){const el=$('asdoc-'+kind);if(!el)return;const w=window.open('','_blank');if(!w){toast('Permite janelas pop-up para guardar em PDF.');return}
 const T={plan:'Plano CloseStone',strategy:'Estratégia de candidatura',cv:'CV',letter:'Carta'}[kind];
 w.document.write(`<!doctype html><html lang="pt"><head><meta charset="utf-8"><title>${T} · ${esc(S.name||'')}</title><style>@font-face{font-family:'Schibsted Grotesk';src:url(${location.origin}/fonts/schibsted-grotesk-latin-wght-normal.woff2) format('woff2');font-weight:400 900}body{font-family:'Schibsted Grotesk',Arial,sans-serif;color:#0B1B33;margin:0;padding:36px 44px;font-size:11pt;line-height:1.5}h1{font-size:22pt;margin:0;letter-spacing:-.02em}h2{font-size:12pt;color:#0A2142;border-bottom:1.5px solid #F0921C;padding-bottom:3px;margin:18px 0 8px;letter-spacing:.02em}h3{font-size:11.5pt;margin:14px 0 6px;color:#0A2142}ul{margin:4px 0 8px;padding-left:18px}li{margin:2px 0}.card{border:1px solid #E2E8F0;border-radius:10px;padding:12px 16px;margin:10px 0;break-inside:avoid}.ttl{margin:4px 0 2px;color:#56657C}.ct{color:#56657C;font-size:10pt;margin:0 0 10px}.r{display:flex;justify-content:space-between;gap:12px}.r span{color:#56657C;font-size:10pt;white-space:nowrap}.org{color:#56657C;font-size:10pt}.it{margin:0 0 10px}.astools,.asnext,.asweek input,button{display:none!important}.g2,.astiers{display:block}.lvl{font-weight:700;color:#B8650A}.sig{margin-top:28px}.letdoc p{margin:0 0 11px}.who,.to,.subj{margin:0 0 6px}@page{margin:14mm}</style></head><body>${el.innerHTML}</body></html>`);
 w.document.close();setTimeout(()=>{w.focus();w.print()},450)}
document.addEventListener('click',e=>{const t=e.target.closest('[data-ast],[data-asregen],[data-asprint],[data-ascopy],[data-assave]');if(!t||!$('mainAluno')?.contains(t))return;const d=t.dataset,A=asSt();
 if(d.ast){A.tab=d.ast;renderAluno();scrollTo(0,0)}
 else if(d.asregen){const k=d.asregen;if(k==='cv')asGen('cv',{cv_atual:(A.docs.cv||{})._src||''});else if(k==='letter'){const r=(A.docs.letter||{})._req;if(r)asGen('letter',r);else{A.tab='carta';renderAluno()}}else asGen(k)}
 else if(d.asprint)asPrint(d.asprint)
 else if(d.ascopy){const el=$('asdoc-'+d.ascopy);if(el)navigator.clipboard.writeText(el.innerText).then(()=>toast('Texto copiado.'),()=>toast('Não foi possível copiar.'))}
 else if(d.assave)asSaveDoc(d.assave)});
document.addEventListener('submit',async e=>{const f=e.target;if(!f||!['asForm','asCvForm','asLetForm'].includes(f.id))return;e.preventDefault();const A=asSt();
 if(f.id==='asForm'){if(await asSaveIntake(f))asGen('plan')}
 else if(f.id==='asCvForm'){asGen('cv',{cv_atual:String(new FormData(f).get('cv_atual')||'').slice(0,5000)})}
 else{const o={};new FormData(f).forEach((v,k)=>{o[k]=String(v).trim().slice(0,1500)});asGen('letter',o)}});
document.addEventListener('input',e=>{const t=e.target;if(t&&t.dataset&&t.dataset.asedit){const A=asSt(),k=t.dataset.asedit;if(!A.dirty[k]){A.dirty[k]=true;const b=document.querySelector(`[data-assave="${k}"]`);if(b){b.disabled=false;b.classList.remove('gh');b.classList.add('or');b.textContent='Guardar alterações'}}}});
document.addEventListener('change',e=>{const t=e.target;if(t&&t.dataset&&t.dataset.aswk!==undefined){const A=asSt(),p=A.docs.plan;if(!p)return;p._wk=p._wk||[];p._wk[+t.dataset.aswk]=t.checked;sb.from('assistant_docs').update({content:p,updated_at:new Date().toISOString()}).eq('user_id',S.uid).eq('kind','plan').then(()=>{})}});
'''
R("\nboot();\n\n}", ASJS + "\nboot();\n\n}")

ASCSS = r'''
<style>
.astabs{display:flex;gap:6px;margin:0 0 18px;min-width:0;overflow-x:auto;scrollbar-width:none;padding:4px;background:var(--card);border:1px solid var(--line);border-radius:999px;width:max-content;max-width:100%}
.astabs::-webkit-scrollbar{display:none}.astabs button{flex:none}
.astabs button{display:flex;align-items:center;gap:8px;border:0;background:none;font:600 14px/1 inherit;font-family:inherit;color:var(--mute);padding:9px 14px 9px 9px;border-radius:999px;cursor:pointer;white-space:nowrap}
.astabs button[aria-selected=true]{background:light-dark(#0A2142,#1E3A66);color:#fff}
.astabs .n{width:22px;height:22px;border-radius:50%;display:grid;place-items:center;font-size:12px;background:var(--soft);color:var(--mute)}
.astabs .n.ok{background:var(--orange);color:#0A2142}
.astabs button[aria-selected=true] .n:not(.ok){background:#ffffff26;color:#fff}
.asform .asgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:4px 16px;padding:4px 22px 6px}
.asfi.w{grid-column:1/-1}.asfi .lbl{margin-top:10px}.asfi textarea.in{resize:vertical;min-height:84px}
.asbar{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;padding:16px 22px;border-top:1px solid var(--line);margin-top:14px}
.asbusy{display:flex;gap:16px;align-items:center;padding:28px}
.asspin{width:34px;height:34px;border-radius:50%;border:3px solid var(--soft);border-top-color:var(--orange);animation:asr 1s linear infinite;flex:none}
@keyframes asr{to{transform:rotate(360deg)}}
.asempty{text-align:center;padding:48px 24px}.asempty h2{margin:14px 0 6px}.asempty p{max-width:460px;margin:0 auto 18px}
.asic{width:46px;height:46px;border-radius:14px;background:var(--hi);color:var(--hiText);display:inline-grid;place-items:center;flex:none}
.ashero{display:flex;gap:16px;padding:24px;align-items:flex-start}.ashero h2{font-size:22px;margin:4px 0 8px;letter-spacing:-.02em}.ashero p{margin:0;color:var(--ink)}
.asul{margin:8px 0 0;padding:0;list-style:none;display:grid;gap:8px}
.asul li{position:relative;padding-left:20px;font-size:14.5px;line-height:1.5}
.asul li:before{content:"";position:absolute;left:4px;top:8px;width:7px;height:7px;border-radius:50%;background:light-dark(#0A2142,#9DBCE8)}
.asul.ok li:before{background:var(--ok)}.asul.or li:before{background:var(--orange)}
.asalt{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin-top:12px}
.asalt div,.asdocs div{display:flex;flex-direction:column;gap:3px;background:var(--soft);border-radius:12px;padding:12px 14px}
.asdocs{display:grid;gap:8px;margin-top:10px}
.asweek{display:grid;gap:8px;margin-top:10px}.asweek label{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;border:1px solid var(--line);border-radius:12px;cursor:pointer;font-size:14.5px}
.asweek input{margin-top:3px;accent-color:var(--orange);width:16px;height:16px;flex:none}
.asweek input:checked+span{text-decoration:line-through;color:var(--mute)}
.astime{list-style:none;margin:14px 0 0;padding:0 0 0 22px;border-left:2px solid var(--line)}
.astime>li{position:relative;padding:0 0 18px 6px}.astime>li:before{content:"";position:absolute;left:-30px;top:3px;width:14px;height:14px;border-radius:50%;background:var(--card);border:3px solid var(--orange)}
.astime .when{display:block;font-size:13px;color:var(--mute);font-weight:600}.astime b{display:block;margin:2px 0}
.asmod{display:flex;gap:10px;align-items:flex-start;padding:7px 0;border-bottom:1px solid var(--line)}.asmod .tag{flex:none}
.asdocwrap>*,.asdocwrap>.g2{margin:0 0 14px}.asdocwrap .g2{gap:14px}.asdocwrap .g2>.card{margin:0}
.asquote{margin:4px 0 18px;padding:18px 22px;border-left:3px solid var(--orange);background:var(--hi);color:var(--hiText);border-radius:0 14px 14px 0;font-weight:600}
.asnext{display:flex;justify-content:flex-end;align-items:center;gap:14px;margin:8px 0 24px}
.astools{display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap;margin:0 0 12px}
.astiers{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-bottom:16px}
.astier{padding:20px;border-top:4px solid light-dark(#0A2142,#9DBCE8)}.astier.t-amb{border-top-color:var(--orange)}.astier.t-seg{border-top-color:#6FA8F0}
.astier .lvl{font-weight:700;font-size:15px}.astier.t-amb .lvl{color:var(--hiText)}.astier p{margin:12px 0 0}
.plg:has(>.pl.hot){grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}
.plg:has(>.pl.hot) .pp{white-space:nowrap;font-size:clamp(22px,2vw,28px)}
.plg .pl .tag{white-space:normal;max-width:100%}
.asnote{display:flex;gap:6px;align-items:flex-start;margin:4px 2px 14px}
.aspaper{background:var(--soft);border:1px solid var(--line);border-radius:20px;padding:16px;margin-bottom:16px}
.aspeh{display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin:0 4px 12px}
.aseditable{outline:0}.aseditable:focus-within .asdoc{box-shadow:0 0 0 3px #F0921C55}
.asdoc{background:#fff;color:#0B1B33;max-width:820px;margin:0 auto;padding:48px 56px;border-radius:6px;box-shadow:0 1px 2px #0A21420d,0 18px 40px -24px #0A214240;font-size:15px;line-height:1.6}
.cvdoc h1{font-size:30px;letter-spacing:-.03em;margin:0}.cvdoc .ttl{margin:4px 0 2px;color:#56657C;font-size:16px}.cvdoc .ct{color:#56657C;font-size:14px;margin:0 0 6px}
.cvdoc h2{font-size:13px;font-weight:700;letter-spacing:.06em;color:#0A2142;border-bottom:2px solid #F0921C;padding-bottom:4px;margin:22px 0 10px}
.cvdoc p{margin:0 0 8px}.cvdoc .it{margin:0 0 12px}.cvdoc .r{display:flex;justify-content:space-between;gap:12px}.cvdoc .r span{color:#56657C;font-size:13.5px;white-space:nowrap}.cvdoc .org{color:#56657C;font-size:14px}
.cvdoc .asul li:before{background:#0A2142}
.letdoc p{margin:0 0 14px}.letdoc .who,.letdoc .to,.letdoc .subj{margin:0 0 6px}.letdoc .subj{margin-bottom:22px}.letdoc .sig{margin-top:34px;font-weight:600}
@media(max-width:900px){.asform .asgrid{grid-template-columns:1fr 1fr}.astiers{grid-template-columns:1fr}}
.tbar .ibtn[data-thm]{display:grid!important}
@media(max-width:600px){.asform .asgrid{grid-template-columns:1fr;padding:4px 16px}.asdoc{padding:26px 20px;font-size:14px}.cvdoc h1{font-size:24px}.asbar{padding:14px 16px}.asbar .btn{width:100%;justify-content:center}.astabs{border-radius:16px;width:100%}.asnext{justify-content:stretch;flex-direction:column;align-items:stretch}.asnext .btn{justify-content:center}}
</style>
</head>'''
R('</style>\n</head>', '</style>' + ASCSS)
