# Ações que gravam na base de dados

# Router com sessão
RF('function show(){', 'function snap(){', r'''function show(){if(typeof closeDr==='function')closeDr();let h=location.hash.slice(1);if(h!=='aluno'&&h!=='admin')h='entrar';if(!S.uid&&(h==='aluno'||h==='admin'))h='entrar';if(S.uid&&h==='entrar'){history.replaceState(null,'','#'+(S.isAdmin?'admin':'aluno'));h=S.isAdmin?'admin':'aluno'}if(h==='admin'&&!S.isAdmin){history.replaceState(null,'','#aluno');h='aluno'}const v=h==='aluno'||h==='admin'?h:'entrar';$('entrar').style.display=v==='entrar'?'':'none';$('aluno').classList.toggle('on',v==='aluno');$('admin').classList.toggle('on',v==='admin');if(v==='aluno'){renderAluno();if(!S.onb&&!S.isAdmin)setTimeout(openOnb,350)}document.querySelectorAll('.app').forEach(a=>a.classList.toggle('mini',!!S.mini));if(v==='admin')renderAdmin();snap()}
''')
R("function snap(){window.claude?.hot?.snapshot?.(()=>S)}", "function snap(){}")

# Login
RF("$('roleAluno').onclick=", "\ndocument.addEventListener('click',e=>{const t=e.target.closest('button,tr.cl')", r'''let LM='in';
function lgMode(m){LM=m;const up=m==='up',rs=m==='reset',np=m==='newpw';$('lgUp').hidden=!up;$('lgMail').hidden=np;$('lgPw').hidden=rs;$('lgSeg').hidden=rs||np;$('lgF').hidden=np;$('lgErr').hidden=true;$('lgOk').hidden=true;
 document.querySelectorAll('#lgSeg [data-lm]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.lm===m));
 $('lgT').textContent=up?'Criar conta':rs?'Recuperar acesso':np?'Nova palavra-passe':'Entrar na plataforma';
 $('lgS').textContent=up?'Cria a tua conta e escolhe o plano a seguir.':rs?'Enviamos-te um link para definires uma nova palavra-passe.':np?'Escolhe uma palavra-passe com pelo menos 8 caracteres.':'Usa o e-mail com que criaste a tua conta.';
 $('lgGo').textContent=up?'Criar conta':rs?'Enviar link':np?'Guardar palavra-passe':'Entrar';
 $('pass').autocomplete=up||np?'new-password':'current-password';
 $('lgF').innerHTML=rs?'<button type="button" class="lnk" data-lm="in" style="padding:0">Voltar a entrar</button>':'<button type="button" class="lnk" data-lm="reset" style="padding:0">Esqueci-me da palavra-passe</button>'}
document.addEventListener('click',e=>{const b=e.target.closest('[data-lm]');if(b)lgMode(b.dataset.lm)});
const lgErr=t=>{const e=$('lgErr');e.textContent=t;e.hidden=false;$('lgOk').hidden=true};
const lgOk=t=>{const e=$('lgOk');e.textContent=t;e.hidden=false;$('lgErr').hidden=true};
$('loginForm').addEventListener('submit',async e=>{e.preventDefault();const em=$('email').value.trim().toLowerCase(),pw=$('pass').value,go=$('lgGo');
 if(LM!=='newpw'&&!/^\S+@\S+\.\S+$/.test(em))return lgErr('Escreve um e-mail válido.');
 if((LM==='in'||LM==='up'||LM==='newpw')&&pw.length<8)return lgErr('A palavra-passe tem de ter pelo menos 8 caracteres.');
 if(LM==='up'&&$('lgName').value.trim().length<2)return lgErr('Escreve o teu nome completo.');
 go.disabled=true;const old=go.textContent;go.textContent='Um momento…';
 try{
  if(LM==='in'){const{error}=await sb.auth.signInWithPassword({email:em,password:pw});if(error)throw error}
  else if(LM==='up'){const{data,error}=await sb.auth.signUp({email:em,password:pw,options:{data:{name:$('lgName').value.trim(),country:$('lgCty').value},emailRedirectTo:location.origin+location.pathname}});if(error)throw error;if(!data.session){lgOk('Conta criada. Enviámos um e-mail para '+em+': abre o link para confirmar e depois entra aqui.');lgMode('in');$('email').value=em;lgOk('Conta criada. Confirma o teu e-mail com o link que enviámos e depois entra aqui.')}}
  else if(LM==='reset'){const{error}=await sb.auth.resetPasswordForEmail(em,{redirectTo:location.origin+location.pathname});if(error)throw error;lgOk('Se existir uma conta com '+em+', vais receber um link para definir uma nova palavra-passe.')}
  else if(LM==='newpw'){const{error}=await sb.auth.updateUser({password:pw});if(error)throw error;lgOk('Palavra-passe guardada.');await loadAll();location.hash=S.isAdmin?'admin':'aluno';show()}
 }catch(err){lgErr(authErr(err))}finally{go.disabled=false;go.textContent=old}});
document.querySelectorAll('[data-out]').forEach(b=>b.onclick=async()=>{await sb.auth.signOut();location.hash='entrar';location.reload()});
''')

# Clique principal
R("""else if(d.chk){const c=S.chk[d.chk];S.chk[d.chk]=c==='ok'?undefined:c==='rev'?'ok':'rev';rerender()}""",
  """else if(d.chk){const c=S.chk[d.chk];S.chk[d.chk]=c==='ok'?undefined:c==='rev'?'ok':'rev';saveChk(d.chk);rerender()}""")
R("""else if(d.dl!==undefined)toast('No protótipo o download está desativado. Na versão real, o ficheiro abre aqui.');""", """else if(d.dl)download(d.dl);""")
R("""else if(d.msg!==undefined)toast('Na versão real, abre uma conversa com o aluno.');""", "")
R("""else if(t.id==='doneBtn'){const c=S.lesson;if(S.done.includes(c))S.done=S.done.filter(x=>x!==c);""", """else if(t.id==='doneBtn'){const c=S.lesson;saveDone(c,!S.done.includes(c));if(S.done.includes(c))S.done=S.done.filter(x=>x!==c);""")
R("""else if(d.pub){const a=S.added.find(x=>x.code===d.pub);if(a){a.pub=!a.pub;rerender()}}""", """else if(d.pub)togglePub(d.pub);""")
RF("""else if(d.del){const code=d.del,""", "\n});\n$('scrim').onclick=closeDr;", """else if(d.del)delLesson(d.del);""")
R("""if(d.sw){const k=d.sw;if(k.startsWith('pay-')){const q=k.slice(4);S.payc[q]=!S.payc[q]}else if(k!=='dl')S.prot[k]=!S.prot[k];rerender();return}""",
  """if(d.sw){const k=d.sw;if(k.startsWith('m-')){const[,c,...mm]=k.split('-');const m=mm.join('-');SET.methods=SET.methods||{};SET.methods[c]=SET.methods[c]||{};SET.methods[c][m]=SET.methods[c][m]===false;saveSet('methods',SET.methods)}else if(k!=='dl'){S.prot[k]=!S.prot[k];saveSet('protection',S.prot)}rerender();return}""")
R("""if(t.id==='note'&&S.lesson){S.notes[S.lesson]=t.value;snap();return}""", """if(t.id==='note'&&S.lesson){S.notes[S.lesson]=t.value;saveNote(S.lesson);return}""")
RF("""document.addEventListener('submit',e=>{if(e.target.id!=='askForm')return;""", "\n\nfunction openUp(){", r'''document.addEventListener('submit',e=>{if(e.target.id!=='askForm')return;e.preventDefault();const v=$('askIn').value.trim();if(!v||S.asking)return;$('askIn').value='';askAgent(v)});''')

# Carregar aula nova (real)
RF("$('upForm').addEventListener('submit',e=>{", "\n\n\n/* ---------- Comunidade", r'''$('upForm').addEventListener('submit',async e=>{e.preventDefault();const vid=$('upVid').files[0],mat=$('upMat').files[0];const mod=$('upMod').value,code=$('upCode').value.trim().toUpperCase(),name=$('upName').value.trim(),dur=+$('upDur').value||10,pub=$('upPub').checked;
 if(!/^[A-Z0-9][A-Z0-9.\-]{1,30}$/.test(code)){toast('O código só pode ter letras, números, pontos e hífenes.');return}
 if(LES[code]){toast('Já existe uma aula com o código '+code+'.');return}
 if(vid&&vid.size>50*1048576){toast('O vídeo tem mais de 50 MB. Comprime-o ou usa um serviço de vídeo (ver nota em Conteúdos).');return}
 $('upGo').disabled=true;$('upProg').style.display='';const bar=$('upProg').querySelector('i');bar.style.width='5%';$('upTxt').textContent='A criar a aula…';
 const m=MODS.find(x=>x.id===mod);const{error}=await sb.from('lessons').insert({code,module_id:mod,title:name,minutes:dur,material:mat?mat.name.replace(/\.[^.]+$/,''):'Material da aula',sheet:!!mat&&/\.(xlsx|xls|csv)$/i.test(mat.name),sort:m?m.les.length:99,published:pub});
 if(error){toast(cleanErr(error));$('upGo').disabled=false;$('upProg').style.display='none';return}
 try{if(vid)await uploadMedia('videos',code,mod,vid,p=>{bar.style.width=(5+p*(mat?.7:.95))+'%';$('upTxt').textContent='A carregar o vídeo… '+Math.round(p*100)+'%'});
  if(mat)await uploadMedia('materials',code,mod,mat,p=>{bar.style.width=(vid?75:5)+p*20+'%';$('upTxt').textContent='A carregar o material… '+Math.round(p*100)+'%'})}catch(err){toast('A aula foi criada, mas o ficheiro falhou: '+err.message)}
 bar.style.width='100%';$('upTxt').textContent='Carregado';await loadContent();if(!S.open.includes(mod))S.open.push(mod);S.aTab='conteudos';$('upModal').classList.remove('on');$('upForm').reset();$('upGo').disabled=false;$('upProg').style.display='none';toast('Aula '+code+(pub?' publicada.':' guardada como rascunho.'));rerender()});
''')

# Comunidade
RF("document.addEventListener('click',e=>{const b=e.target.closest('[data-c]')", "\n/* ---------- Percurso", r'''document.addEventListener('click',async e=>{const b=e.target.closest('[data-c]');if(!b||b.tagName==='SELECT'||b.tagName==='FORM')return;const c=b.dataset.c,id=b.dataset.id;const P=()=>S.posts.find(p=>p.id===id);let re=true;
 try{
 if(c==='cg')S.cgSel=id;
 else if(c==='like'){const p=P();p.liked=!p.liked;p.likes+=p.liked?1:-1;rerender();re=false;const r=p.liked?await sb.from('likes').insert({post_id:id,user_id:S.uid}):await sb.from('likes').delete().eq('post_id',id).eq('user_id',S.uid);if(r.error)throw r.error}
 else if(c==='tr')S.openR=S.openR.includes(id)?S.openR.filter(x=>x!==id):[...S.openR,id];
 else if(c==='report'){const{error}=await sb.from('reports').insert({post_id:id,user_id:S.uid});if(error&&error.code!=='23505')throw error;toast('Obrigado. A equipa CloseStone vai rever esta publicação.');re=false}
 else if(c==='remind'){S.remind=S.remind.includes(id)?S.remind.filter(x=>x!==id):[...S.remind,id];saveState();if(S.remind.includes(id))toast('Guardado. Vais ver o lembrete no painel.')}
 else if(c==='ask'){re=false;const i=$('postIn');if(i){i.value='@'+id+' ';i.focus()}else toast('Abre um grupo onde possas publicar.')}
 else if(c==='copy'){re=false;navigator.clipboard?.writeText(id).then(()=>toast('Código '+id+' copiado.'),()=>toast('Código: '+id))}
 else if(c==='ct')S.ct=id;
 else if(c==='keep'){const p=P();await dbx(sb.from('posts').update({pending:false,hidden:false}).eq('id',id));await dbx(sb.from('reports').update({resolved:true}).eq('post_id',id));p.rep=0;p.pend=false;toast('Publicação mantida.')}
 else if(c==='rm'){if(!confirm('Apagar esta publicação? Não dá para desfazer.'))return;await dbx(sb.from('posts').delete().eq('id',id));S.posts=S.posts.filter(p=>p.id!==id);toast('Publicação apagada.')}
 else if(c==='pin'){const p=P();await dbx(sb.from('posts').update({pinned:!p.pin}).eq('id',id));p.pin=!p.pin}
 else if(c==='hide'){const p=P();await dbx(sb.from('posts').update({hidden:!p.hidden}).eq('id',id));p.hidden=!p.hidden}
 else if(c==='gon'){const g=S.cg.find(x=>x.id===id);await dbx(sb.from('groups').update({active:!g.on}).eq('id',id));g.on=!g.on}
 else if(c==='gdel'){if(!confirm('Apagar o grupo e todas as publicações dele?'))return;await dbx(sb.from('groups').delete().eq('id',id));S.cg=S.cg.filter(g=>g.id!==id);toast('Grupo apagado.')}
 else if(c==='sus'){const m=S.mem[+id];await dbx(sb.from('profiles').update({blocked:!m.sus}).eq('id',m.id));m.sus=!m.sus;const st=STUD.find(s=>s.id===m.id);if(st)st.blocked=m.sus;toast(m.name+(m.sus?' já não pode publicar.':' pode voltar a publicar.'))}
 else if(c==='pon'){const p=S.partners.find(x=>x.id===id);p.on=!p.on;await saveCom()}
 else if(c==='pdel'){S.partners=S.partners.filter(p=>p.id!==id);await saveCom();toast('Parceiro apagado.')}
 else if(c==='sdel'){S.sess=S.sess.filter(s=>s.id!==id);await saveCom();toast('Sessão cancelada.')}
 else if(c==='cs'){S.cset[id]=!S.cset[id];await saveCom()}
 else re=false;
 }catch(err){toast(cleanErr(err));re=true}
 if(re)rerender()});
document.addEventListener('change',async e=>{const t=e.target;try{if(t.dataset.c==='gmin'){const g=S.cg.find(g=>g.id===t.dataset.id);g.min=+t.value;await dbx(sb.from('groups').update({min_plan:g.min}).eq('id',g.id));toast('Plano mínimo atualizado.')}else if(t.dataset.c==='role'){const m=S.mem[+t.dataset.id];await dbx(sb.from('profiles').update({badge:t.value}).eq('id',m.id));m.role=t.value;toast(m.name+' é agora '+t.value+'.');rerender()}}catch(err){toast(cleanErr(err))}});
let rulesT;document.addEventListener('input',e=>{if(e.target.id==='rules'){S.rules=e.target.value;clearTimeout(rulesT);rulesT=setTimeout(saveCom,700)}});
document.addEventListener('submit',async e=>{const f=e.target;
 try{
 if(f.id==='postForm'){e.preventDefault();const v=$('postIn').value.trim();if(!v)return;if(!S.cset.links&&!S.isAdmin&&/https?:\/\/|www\./i.test(v)){toast('Links não são permitidos na comunidade.');return}const{data,error}=await sb.from('posts').insert({group_id:S.cgSel||S.cg[0].id,body:v,user_id:S.uid}).select().single();if(error)throw error;S.posts.unshift(mapPost(data));recount();toast(data.pending?'Publicação enviada para aprovação.':'Publicado no grupo.');rerender()}
 else if(f.classList.contains('repf')){e.preventDefault();const i=f.querySelector('input'),v=i.value.trim();if(!v)return;if(!S.cset.links&&!S.isAdmin&&/https?:\/\/|www\./i.test(v)){toast('Links não são permitidos na comunidade.');return}const{data,error}=await sb.from('replies').insert({post_id:f.dataset.id,body:v,user_id:S.uid}).select().single();if(error)throw error;S.posts.find(p=>p.id===f.dataset.id).reps.push({au:data.author_name,role:data.author_badge,txt:data.body});rerender()}
 else if(f.id==='gForm'){e.preventDefault();const g={id:'g'+Date.now().toString(36),name:$('gName').value.trim(),descr:$('gDesc').value.trim()||'Novo grupo',min_plan:+$('gMin').value,sort:S.cg.length};await dbx(sb.from('groups').insert(g));S.cg.push({id:g.id,name:g.name,desc:g.descr,min:g.min_plan,on:true,m:0});toast('Grupo criado.');rerender()}
 else if(f.id==='pForm'){e.preventDefault();S.partners.push({id:'pa'+Date.now().toString(36),name:$('paName').value.trim(),cat:$('paCat').value.trim()||'Outro',offer:$('paOffer').value.trim(),code:$('paCode').value.trim().toUpperCase(),on:true});await saveCom();toast('Parceiro adicionado.');rerender()}
 else if(f.id==='sForm'){e.preventDefault();const d=new Date($('sDate').value).getTime();if(!d){toast('Escolhe a data e a hora.');return}S.sess.push({id:'s'+Date.now().toString(36),title:$('sTitle').value.trim(),d,host:$('sHost').value.trim()||'Equipa CloseStone'});await saveCom();toast('Sessão agendada. Os alunos já a veem.');rerender()}
 }catch(err){toast(cleanErr(err))}});
''')

# Extensões: pagamento, documentos, admin
RF("document.addEventListener('click',e=>{const b=e.target.closest('[data-co],[data-cty]", "function bellA(){", r'''document.addEventListener('click',async e=>{const b=e.target.closest('[data-co],[data-cty],[data-coc],[data-mth],[data-cpa],[data-pay],[data-close],[data-legal],[data-cert],[data-cdl],[data-prop],[data-annx],[data-pref],[data-dexp],[data-ddel],[data-dok],[data-dfx],[data-dfix],[data-anndel],[data-cpon],[data-cpdel],[data-mv],[data-ed],[data-eds],[data-ext],[data-rst],[data-mem],[data-fs],[data-opay],[data-ocan],[data-proofv],[data-dopen],[data-dview],[data-howpay],[data-rename],[data-pwd],[data-manual],[data-reqdone]');if(!b)return;const d=b.dataset;
 try{
 if(d.co){openCheckout(d.co,d.kind)}
 else if(d.cty){S.cty=d.cty;rerender()}
 else if(d.coc){CO.c=d.coc;CO.m=meth(CO.c)[0]?.[0]||'';CO.tel=$('coTel')?.value||CO.tel;CO.q=null;renderCo();quote()}
 else if(d.mth){CO.m=d.mth;CO.tel=$('coTel')?.value||CO.tel;renderCo()}
 else if(d.cpa!==undefined){const v=$('coCp').value.trim().toUpperCase();CO.tel=$('coTel')?.value||CO.tel;if(!v)return;CO.cp=v;await quote(v);if(CO.pct)toast('Desconto de '+CO.pct+'% aplicado.')}
 else if(d.pay!==undefined){const t=$('coTel');if(t&&t.value.replace(/\D/g,'').length<8){toast('Escreve um número de telemóvel válido.');t.focus();return}CO.tel=t?.value.trim()||'';CO.cp=$('coCp')?.value.trim().toUpperCase()||CO.cp;await payDone()}
 else if(d.close){$(d.close).classList.remove('on')}
 else if(d.legal){openLegal(d.legal)}
 else if(d.cert!==undefined)openCert();
 else if(d.cdl!==undefined)printCert();
 else if(d.prop!==undefined){await dbx(sb.from('requests').insert({user_id:S.uid,kind:'premium',message:'Pedido de proposta Consultoria Premium'}));toast('Pedido enviado. A equipa CloseStone contacta-te em 24 horas.')}
 else if(d.annx){S.annSeen=[...(S.annSeen||[]),d.annx];saveState();rerender()}
 else if(d.pref){S.pref[d.pref]=!S.pref[d.pref];await dbx(sb.from('profiles').update({prefs:S.pref}).eq('id',S.uid));rerender()}
 else if(d.dexp!==undefined){if(S.reqs.some(r=>r.kind==='export'&&r.status==='open'))return;const{data}=await dbx(sb.from('requests').insert({user_id:S.uid,kind:'export'}).select().single());S.reqs.push(data);toast('Pedido registado. Recebes a cópia dos teus dados por e-mail.');rerender()}
 else if(d.ddel!==undefined){if(S.reqs.some(r=>r.kind==='delete'&&r.status==='open'))return;if(!confirm('Pedir a eliminação da tua conta? Vamos confirmar por e-mail antes de apagar.'))return;const{data}=await dbx(sb.from('requests').insert({user_id:S.uid,kind:'delete'}).select().single());S.reqs.push(data);toast('Pedido de eliminação enviado. Vamos confirmar por e-mail.');rerender()}
 else if(d.dok){await dbx(sb.from('documents').update({status:'ok',admin_note:null,reviewed_at:new Date().toISOString()}).eq('id',d.dok));const x=S.odocs.find(y=>y.id===d.dok);if(x){x.st='ok';x.note=''}toast('Documento aprovado.');rerender()}
 else if(d.dfx){const f=$('fx-'+d.dfx);f.hidden=!f.hidden;if(!f.hidden)$('fxi-'+d.dfx).focus()}
 else if(d.dfix){const note=$('fxi-'+d.dfix).value.trim()||'Documento a corrigir.';await dbx(sb.from('documents').update({status:'fix',admin_note:note,reviewed_at:new Date().toISOString()}).eq('id',d.dfix));const x=S.odocs.find(y=>y.id===d.dfix);if(x){x.st='fix';x.note=note}toast('Pedido de correção enviado ao aluno.');rerender()}
 else if(d.anndel){if(!confirm('Apagar este aviso?'))return;await dbx(sb.from('announcements').delete().eq('id',d.anndel));S.ann=S.ann.filter(a=>a.id!==d.anndel);rerender()}
 else if(d.cpon){const c=S.cp[+d.cpon];await dbx(sb.from('coupons').update({active:!c.on}).eq('code',c.code));c.on=!c.on;rerender()}
 else if(d.cpdel){const c=S.cp[+d.cpdel];if(!confirm('Apagar o cupão '+c.code+'?'))return;await dbx(sb.from('coupons').delete().eq('code',c.code));S.cp.splice(+d.cpdel,1);rerender()}
 else if(d.mv){const[mid,code,dir]=d.mv.split('|');const m=MODS.find(x=>x.id===mid);const arr=m.les.map(l=>l[0]);const i=arr.indexOf(code),j=i+(+dir);if(j<0||j>=arr.length)return;[arr[i],arr[j]]=[arr[j],arr[i]];[m.les[i],m.les[j]]=[m.les[j],m.les[i]];rerender();await dbx(sb.rpc('admin_reorder',{p_module:mid,p_codes:arr}))}
 else if(d.ed){S.edit=d.ed;rerender();setTimeout(()=>{const i=$('edIn');i?.focus();i?.select()},20)}
 else if(d.eds){const i=$('edIn');if(!i||!i.value.trim())return;const up={title:i.value.trim(),minutes:+$('edDur').value||10,material:$('edMat').value.trim()||'Material da aula',summary:$('edSum').value.trim()||null,updated_at:new Date().toISOString()};await dbx(sb.from('lessons').update(up).eq('code',d.eds));S.edit=null;await loadContent();toast('Aula atualizada. Os alunos já veem a alteração.');rerender()}
 else if(d.rst){const s=STUD[+d.rst];const{error}=await sb.auth.resetPasswordForEmail(s.email,{redirectTo:location.origin+location.pathname});if(error)throw error;toast('Link para definir a palavra-passe enviado para '+s.email+'.')}
 else if(d.ext){const[i,mo]=d.ext.split('|');const s=STUD[+i];const base=Math.max(s.exp||0,Date.now());const nd=new Date(base);nd.setMonth(nd.getMonth()+(+mo));const up={access_until:nd.toISOString()};if(!s.plan)up.plan='Primeiro Passo';await dbx(sb.from('profiles').update(up).eq('id',s.id));s.exp=nd.getTime();if(!s.plan)s.plan='Primeiro Passo';toast('Acesso de '+s.name+' prolongado até '+dd(s.exp)+'.');openStu(+i);rerender()}
 else if(d.mem){const s=STUD[+d.mem];const until=s.member?null:new Date(Date.now()+365*DAY).toISOString();await dbx(sb.from('profiles').update({member_until:until}).eq('id',s.id));s.member=until?new Date(until).getTime():null;toast(until?s.name+' é Membro até '+dd(until)+'.':s.name+' deixou de ser Membro.');openStu(+d.mem)}
 else if(d.fs!==undefined){S.fs=d.fs;rerender()}
 else if(d.opay){const s=SALES.find(x=>x.id===d.opay);if(!confirm('Confirmar o pagamento de '+s.name+' ('+s.valTxt+')? O plano '+s.plan+' fica ativo de imediato.'))return;await dbx(sb.from('orders').update({status:'paid'}).eq('id',d.opay));toast('Pagamento confirmado. O acesso de '+s.name+' está ativo.');await loadAdmin();rerender()}
 else if(d.ocan){const s=SALES.find(x=>x.id===d.ocan);if(!confirm('Cancelar o pedido '+s.ref+' de '+s.name+'?'))return;await dbx(sb.from('orders').update({status:'cancelled'}).eq('id',d.ocan));s.st='Cancelado';toast('Pedido cancelado.');rerender()}
 else if(d.proofv){const s=SALES.find(x=>x.id===d.proofv);await openSigned('proofs',s.proof)}
 else if(d.dopen){const x=S.odocs.find(y=>y.id===d.dopen);await openSigned('documents',x.path)}
 else if(d.dview){const x=S.docs.find(y=>y.id===d.dview);await openSigned('documents',x.path)}
 else if(d.howpay){const o=S.orders.find(x=>x.id===d.howpay);CO={plan:o.plan,kind:o.kind,c:o.country,m:o.method,order:o,step:1,q:null};renderCo();$('co').classList.add('on')}
 else if(d.rename!==undefined){const n=prompt('O teu nome completo',S.name);if(!n||!n.trim())return;await dbx(sb.from('profiles').update({name:n.trim().slice(0,80)}).eq('id',S.uid));S.name=n.trim().slice(0,80);paintMe();rerender()}
 else if(d.pwd!==undefined){const{error}=await sb.auth.resetPasswordForEmail(S.email,{redirectTo:location.origin+location.pathname});if(error)throw error;toast('Enviámos um link para '+S.email+' para definires uma nova palavra-passe.')}
 else if(d.manual!==undefined)openManual();
 else if(d.reqdone){await dbx(sb.from('requests').update({status:'done'}).eq('id',d.reqdone));const r=S.reqs.find(x=>x.id===d.reqdone);if(r)r.status='done';rerender()}
 }catch(err){toast(cleanErr(err))}
});
document.addEventListener('change',async e=>{const t=e.target;
 try{
 if(t.dataset.doc){const f=t.files[0];if(!f)return;await uploadDoc(t.dataset.doc,f)}
 else if(t.dataset.proof){const f=t.files[0];if(!f)return;if(f.size>10*1048576){toast('O comprovativo tem mais de 10 MB.');return}const path=S.uid+'/'+t.dataset.proof+'-'+Date.now()+'.'+(f.name.split('.').pop()||'pdf').toLowerCase();await dbx(sb.storage.from('proofs').upload(path,f,{contentType:f.type||undefined}));await dbx(sb.rpc('attach_proof',{p_order:t.dataset.proof,p_path:path}));const o=S.orders.find(x=>x.id===t.dataset.proof);if(o)o.proof_path=path;toast('Comprovativo enviado. Obrigado!');if($('co').classList.contains('on')&&CO?.order?.id===t.dataset.proof){CO.order.proof_path=path;renderCo()}rerender()}
 else if(t.dataset.sp){const s=STUD[+t.dataset.sp];const plan=t.value||null;const up={plan};if(plan&&(!s.exp||s.exp<Date.now()))up.access_until=new Date(Date.now()+365*DAY).toISOString();await dbx(sb.from('profiles').update(up).eq('id',s.id));s.plan=plan;if(up.access_until)s.exp=new Date(up.access_until).getTime();s.cand=planRank(plan)>=2?(s.cand??0):null;toast(plan?'Plano de '+s.name+' alterado para '+plan+'.':'Plano de '+s.name+' removido.');openStu(+t.dataset.sp);rerender()}
 else if(t.dataset.blk){const s=STUD[+t.dataset.blk];await dbx(sb.from('profiles').update({blocked:t.checked}).eq('id',s.id));s.blocked=t.checked;toast(t.checked?s.name+' já não pode publicar.':s.name+' pode voltar a publicar.')}
 else if(t.dataset.uv||t.dataset.um){const code=t.dataset.uv||t.dataset.um,f=t.files[0];if(!f)return;const kind=t.dataset.uv?'videos':'materials';if(f.size>50*1048576){toast('O ficheiro tem mais de 50 MB, o limite do plano gratuito do Supabase.');return}const st=$('ups-'+code);const mid=LES[code].mod;await uploadMedia(kind,code,mid,f,p=>{if(st)st.textContent=' · a carregar '+Math.round(p*100)+'%'});await loadContent();toast((kind==='videos'?'Vídeo':'Material')+' de '+code+' carregado.');rerender()}
 else if(t.dataset.price){const[c,pl]=t.dataset.price.split('|');const v=Math.max(0,Math.round(+t.value||0));SET.prices[c]=SET.prices[c]||{};SET.prices[c][pl]=v;await saveSet('prices',SET.prices);applyPrices();toast('Preço de '+pl+' atualizado.')}
 else if(t.dataset.pinfo){SET.payment_info=SET.payment_info||{};SET.payment_info[t.dataset.pinfo]=t.value.trim();await saveSet('payment_info',SET.payment_info);toast('Instruções de '+t.dataset.pinfo+' guardadas.')}
 else if(t.dataset.fx){SET.fx=SET.fx||{};SET.fx[t.dataset.fx]=+t.value||0;await saveSet('fx',SET.fx);buildSales();toast('Câmbio atualizado.')}
 }catch(err){toast(cleanErr(err))}
 if(t.type==='file')t.value=''});
document.addEventListener('keydown',e=>{if(e.target.id==='edIn'){if(e.key==='Enter'){e.preventDefault();document.querySelector('[data-eds]')?.click()}if(e.key==='Escape'){S.edit=null;rerender()}}});
document.addEventListener('submit',async e=>{const f=e.target;
 try{
 if(f.id==='annForm'){e.preventDefault();const{data}=await dbx(sb.from('announcements').insert({title:$('annT').value.trim(),body:$('annX').value.trim(),audience:$('annA').value}).select().single());S.ann.push(mapAnn(data));toast('Aviso publicado para os alunos.');rerender()}
 else if(f.id==='cpForm'){e.preventDefault();const code=$('cpC').value.trim().toUpperCase().replace(/[^A-Z0-9]/g,'');if(!code)return;await dbx(sb.from('coupons').insert({code,pct:Math.min(90,Math.max(1,+$('cpP').value||10))}));S.cp.push({code,pct:+$('cpP').value,uses:0,on:true});toast('Cupão '+code+' criado.');rerender()}
 else if(f.id==='manForm'){e.preventDefault();await manualSale()}
 }catch(err){toast(cleanErr(err))}});
''')
