# Camada de dados (Supabase) e arranque
R("function applyProf(){const o=(S.prof||{}).origin||'Moçambique';MODS[2].name='Documentos: '+o}",
  "function applyProf(){const o=(S.prof||{}).origin||'Moçambique';const m2=MODS.find(m=>m.id==='M2');if(m2)m2.name='Documentos: '+o}")
R(" if(rk()<1)return`<div class=\"ph\"><div><h1>Comunidade</h1>", " if(rk()<1&&!S.member&&!S.isAdmin)return`<div class=\"ph\"><div><h1>Comunidade</h1>")
R("const ok=rk()>=sel.min;", "const ok=gOk(sel);")
R("${gs.map(g=>{const l=rk()<g.min;", "${gs.map(g=>{const l=!gOk(g);")

R("const $=id=>document.getElementById(id);", r'''const $=id=>document.getElementById(id);
const REC=location.hash.includes('type=recovery');
const SB_URL='https://apyzyosqcyrvllljqdfq.supabase.co',SB_KEY='sb_publishable_TAAAtmVSjeZZT39d8XWLjg_w5VWNqm5';
const sb=supabase.createClient(SB_URL,SB_KEY,{auth:{persistSession:true,autoRefreshToken:true,detectSessionInUrl:true,flowType:'implicit'}});''')

DATA = r'''
/* ---------- Dados reais (Supabase) ---------- */
const DMAP={cert:'d1',leg:'d2',pass:'d3',decl:'d4',carta:'t1',cv:'t2',crim:'v2'};
const gOk=g=>S.isAdmin||rk()>=g.min||(S.member&&g.min<=2);
function cleanErr(e){const m=(e&&(e.message||e.error_description||e.error))||String(e||'Erro');if(/row-level security|permission denied/i.test(m))return'Não tens permissão para fazer isto.';if(/Failed to fetch|NetworkError/i.test(m))return'Sem ligação à internet. Tenta outra vez.';if(/duplicate key/i.test(m))return'Isto já existe.';return m.replace(/^.*?ERROR:\s*/,'')}
function authErr(e){const m=e?.message||'';if(/Invalid login/i.test(m))return'E-mail ou palavra-passe errados.';if(/not confirmed/i.test(m))return'Ainda não confirmaste o teu e-mail. Abre o link que te enviámos.';if(/already registered|already been registered/i.test(m))return'Já existe uma conta com este e-mail. Entra ou recupera a palavra-passe.';if(/rate limit|security purposes/i.test(m))return'Muitas tentativas seguidas. Espera um minuto e tenta outra vez.';if(/weak|at least/i.test(m))return'Escolhe uma palavra-passe mais forte, com pelo menos 8 caracteres.';return cleanErr(e)}
async function dbx(p){const r=await p;if(r.error)throw r.error;return r}
const first=()=>(S.name||'').trim().split(/\s+/)[0]||'olá';
function greet(){const h=new Date().getHours();return h<12?'Bom dia':h<20?'Boa tarde':'Boa noite'}
const FMTC={MZN:v=>fmt(v)+' MZN',AOA:v=>fmt(v)+' Kz',BRL:v=>'R$ '+fmt(v),EUR:v=>fmt(v)+' €'};
const fmtCur=(v,c)=>(FMTC[c]||(x=>fmt(x)+' '+c))(+v||0);
function ago(t){const s=(Date.now()-t)/1e3;if(s<60)return'agora';if(s<3600)return'há '+Math.floor(s/60)+' min';if(s<86400)return'há '+Math.floor(s/3600)+' h';if(s<172800)return'ontem';if(s<604800)return'há '+Math.floor(s/86400)+' dias';return dd(t)}
function dPct(a,b){if(!a)return'';const p=Math.round((b-a)/a*100);return`<span class="dl" style="${p<0?'color:var(--danger);background:color-mix(in srgb,var(--danger) 12%,transparent)':''}">${p>0?'+':''}${p}%</span>`}
function dNum(a,b){const d=b-a;if(!a&&!b)return'';return`<span class="dl" style="${d<0?'color:var(--danger);background:color-mix(in srgb,var(--danger) 12%,transparent)':''}">${d>0?'+':''}${d}</span>`}
function funnel(){const r=s=>planRank(s.plan);return[['Contas criadas',STUD.length],['Com plano',STUD.filter(s=>s.plan).length],['Método CloseStone ou acima',STUD.filter(s=>r(s)>=1).length],['Dossiê Pronto ou acima',STUD.filter(s=>r(s)>=2).length]]}
function reqCard(){const L={export:'Pedido de cópia dos dados',delete:'Pedido de eliminação da conta',premium:'Proposta de Consultoria Premium',contact:'Contacto'};const byId=Object.fromEntries(STUD.map(s=>[s.id,s]));const o=S.reqs.filter(r=>r.status==='open');return`<div class="card"><div class="ch"><h2>Pedidos de alunos</h2><span class="sm muted">${o.length} por tratar</span></div>${o.map(r=>{const s=byId[r.user_id];return`<div class="ord"><span style="flex:1;min-width:200px"><b>${L[r.kind]||r.kind}</b><br><span class="sm muted">${esc(s?.name||'Aluno')} · ${esc(s?.email||'')} · ${dd(r.created_at)}</span></span>${s?`<a class="btn gh sm" href="mailto:${esc(s.email)}">E-mail</a>`:''}<button type="button" class="btn gh sm" data-reqdone="${r.id}">Marcar como tratado</button></div>`}).join('')||'<p class="empty2" style="margin:0">Sem pedidos por tratar.</p>'}</div>`}
function nextStep(){if(hasAgent()){const it=CHECK.flatMap(g=>g[1]).find(([k])=>S.chk[k]!=='ok');if(!it)return'<div class="v" style="font-size:17px;margin-top:8px">Candidatura pronta</div><span class="tag ok"><i></i>Concluído</span>';return`<div class="v" style="font-size:17px;margin-top:8px">${esc(it[1])}</div><span class="tag ${S.chk[it[0]]==='rev'?'wa':'gr'}"><i></i>${S.chk[it[0]]==='rev'?'Em revisão':'Por fazer'}</span>`}const n=stats().next;if(!S.plan)return'<div class="v" style="font-size:17px;margin-top:8px">Escolher o plano</div><span class="tag wa"><i></i>Por fazer</span>';return n?`<div class="v" style="font-size:17px;margin-top:8px">${esc(n.l[1])}</div><span class="tag gr"><i></i>Aula ${esc(n.l[0])}</span>`:'<div class="v" style="font-size:17px;margin-top:8px">Rever materiais</div><span class="tag ok"><i></i>Aulas concluídas</span>'}
const dayKey=d=>new Date(d).toDateString();
function weekOn(){const t=new Date();const dow=(t.getDay()+6)%7;const mon=new Date(t);mon.setDate(t.getDate()-dow);const set=new Set((S.days||[]).map(dayKey));return[...Array(7)].map((_,i)=>{const d=new Date(mon);d.setDate(mon.getDate()+i);return set.has(d.toDateString())?1:0})}
function streakDays(){const set=new Set((S.days||[]).map(dayKey));let d=new Date();if(!set.has(d.toDateString()))d.setDate(d.getDate()-1);let n=0;while(set.has(d.toDateString())){n++;d.setDate(d.getDate()-1)}return n}
function paintMe(){if(!S.uid)return;$('meName').textContent=S.name;$('meAv').textContent=ini(S.name||'?');$('meAv').style.background=avc(S.name||'?');$('meOrig').textContent=S.prof.origin;$('adName').textContent=S.name;$('adAv').textContent=ini(S.name||'?')}
function applyPrices(){const P=SET.prices||{};if(P.MZ)S.prices={...S.prices,...P.MZ};if(P.AO)PT.AO=P.AO;if(P.BR)PT.BR=P.BR;MEMBRO=P.EU?.['Membro CloseStone']??MEMBRO}
const mapAnn=x=>({id:x.id,title:x.title,txt:x.body,aud:x.audience,d:+new Date(x.created_at)});
function mapPost(x){return{id:x.id,g:x.group_id,au:x.author_name,role:x.author_badge,ctry:x.author_country,t:+new Date(x.created_at),txt:x.body,likes:0,liked:false,pin:x.pinned,hidden:x.hidden,pend:x.pending,mine:x.user_id===S.uid,reps:[],rep:0}}
function recount(){for(const g of S.cg)g.m=S.posts.filter(p=>p.g===g.id&&!p.hidden).length}

async function loadContent(){const[m,l]=await Promise.all([sb.from('modules').select('*').order('sort'),sb.from('lessons').select('code,module_id,title,minutes,material,sheet,summary,sort,published,video_path,material_path').order('sort')]);if(m.error)throw m.error;if(l.error)throw l.error;
 LES={};MODS=m.data.map(x=>({id:x.id,name:x.name,n:x.label,min:x.min_plan,alt:x.alt,les:[]}));
 for(const r of l.data){const mm=MODS.find(y=>y.id===r.module_id);if(!mm)continue;mm.les.push([r.code,r.title,r.minutes,r.material,r.sheet?'x':'']);LES[r.code]={mod:r.module_id,pub:r.published,video:r.video_path,mat:r.material_path,summary:r.summary}}
 applyProf()}

async function loadAll(){const{data:{user}}=await sb.auth.getUser();if(!user){S.uid=null;return}
 S.uid=user.id;S.email=user.email;
 const[pr,st]=await Promise.all([sb.from('profiles').select('*').eq('id',user.id).single(),sb.from('settings').select('key,value')]);
 if(pr.error)throw pr.error;const p=pr.data;
 for(const r of st.data||[])SET[r.key]=r.value;applyPrices();if(SET.protection)S.prot={...S.prot,...SET.protection};
 S.isAdmin=p.role==='admin';S.name=p.name||user.email;S.phone=p.phone||'';
 S.plan=p.plan;S.exp=p.access_until?+new Date(p.access_until):null;
 S.memberUntil=p.member_until?+new Date(p.member_until):null;S.member=!!(S.memberUntil&&S.memberUntil>Date.now());
 if(S.isAdmin&&!S.plan){S.plan='Consultoria Premium';S.exp=null}
 S.prof={origin:['Moçambique','Angola','Brasil'].includes(p.country)?p.country:'Moçambique',level:p.level,dest:p.destination,start:p.start_term};
 S.onb=p.onboarded;S.pref={saver:false,mail:true,wa:true,consent:true,...(p.prefs||{})};const z=p.state||{};S.annSeen=z.annSeen||[];S.remind=z.remind||[];S.mini=!!z.mini;S.qa=z.qa||{};
 S.meC={role:p.badge,sus:p.blocked};
 await loadContent();
 const[pg,nt,ck,dc,od,an,rq]=await Promise.all([
  sb.from('progress').select('lesson_code,done,position,updated_at').eq('user_id',S.uid),
  sb.from('notes').select('lesson_code,body').eq('user_id',S.uid),
  sb.from('checklist').select('item,status').eq('user_id',S.uid),
  sb.from('documents').select('*').eq('user_id',S.uid).order('created_at',{ascending:false}),
  sb.from('orders').select('*').eq('user_id',S.uid).order('created_at',{ascending:false}),
  sb.from('announcements').select('*').order('created_at',{ascending:false}).limit(30),
  sb.from('requests').select('*').eq('user_id',S.uid)]);
 S.done=(pg.data||[]).filter(r=>r.done).map(r=>r.lesson_code);S.pos={};S.days=[];for(const r of pg.data||[]){S.pos[r.lesson_code]=r.position;S.days.push(new Date(r.updated_at))}
 S.notes={};for(const r of nt.data||[])S.notes[r.lesson_code]=r.body;
 S.chk={};for(const r of ck.data||[])S.chk[r.item]=r.status;
 buildDocs(dc.data||[]);
 S.orders=od.data||[];S.ann=(an.data||[]).map(mapAnn);S.reqs=rq.data||[];
 await loadCommunity();
 if(S.isAdmin)await loadAdmin();
 sb.rpc('touch').then(()=>{})}
function buildDocs(rows){S.docRows=rows;S.docs=DOCT.map(([id,name])=>{const x=rows.find(r=>r.item===id);return x?{id,name,st:x.status,file:x.file_name,path:x.path,note:x.status==='fix'?x.admin_note:'',ag:x.agent_note,docId:x.id}:{id,name,st:'none'}});for(const d of S.docs){const k=DMAP[d.id];if(!k)continue;if(d.st==='ok')S.chk[k]='ok';else if(d.st==='rev'&&!S.chk[k])S.chk[k]='rev'}}

async function loadCommunity(){comInit();const com=SET.community||{};S.partners=com.partners||[];S.sess=com.sess||[];S.cset={post:true,approve:false,links:false,...(com.cset||{})};S.rules=com.rules||'';
 if(!(S.isAdmin||myRank()>=1||S.member)){S.cg=[];S.posts=[];S.mem=[];return}
 const[g,p,r,lk,rp]=await Promise.all([sb.from('groups').select('*').order('sort'),sb.from('posts').select('*').order('created_at',{ascending:false}).limit(400),sb.from('replies').select('*').order('created_at'),sb.from('likes').select('post_id,user_id'),S.isAdmin?sb.from('reports').select('post_id').eq('resolved',false):Promise.resolve({data:[]})]);
 S.cg=(g.data||[]).map(x=>({id:x.id,name:x.name,desc:x.descr,min:x.min_plan,on:x.active,m:0}));
 S.posts=(p.data||[]).map(mapPost);const PI=Object.fromEntries(S.posts.map(x=>[x.id,x]));
 for(const x of r.data||[]){const q=PI[x.post_id];if(q)q.reps.push({au:x.author_name,role:x.author_badge,txt:x.body})}
 for(const x of lk.data||[]){const q=PI[x.post_id];if(q){q.likes++;if(x.user_id===S.uid)q.liked=true}}
 for(const x of rp.data||[]){const q=PI[x.post_id];if(q)q.rep=(q.rep||0)+1}
 recount();if(!S.cgSel||!S.cg.some(g=>g.id===S.cgSel))S.cgSel=S.cg.find(g=>g.on&&gOk(g))?.id||S.cg[0]?.id||null;
 if(!S.isAdmin){const seen={};S.mem=S.posts.filter(p=>p.role==='Veterano'&&!seen[p.au]&&(seen[p.au]=1)).map(p=>({name:p.au,role:'Veterano',ctry:p.ctry,uni:'',sus:false}))}}
async function saveCom(){const v={partners:S.partners,sess:S.sess,cset:S.cset,rules:S.rules};SET.community=v;await saveSet('community',v)}

async function loadAdmin(){today=new Date();const[st,od,dc,cp,mc,rq]=await Promise.all([sb.rpc('admin_students'),sb.from('orders').select('*').order('created_at',{ascending:false}).limit(2000),sb.from('documents').select('*').order('created_at',{ascending:false}).limit(1000),sb.from('coupons').select('*').order('created_at'),sb.rpc('admin_module_completion'),sb.from('requests').select('*').order('created_at',{ascending:false}).limit(300)]);
 if(st.error)throw st.error;
 STUD=(st.data||[]).map(r=>{const rank=planRank(r.plan);const avail=MODS.filter(m=>m.id==='VP'?rank>=2:rank>=m.min).reduce((a,m)=>a+m.les.filter(l=>LES[l[0]]?.pub!==false).length,0);const docs=r.docs||{};let c=0;for(const k in W){const dk=Object.keys(DMAP).find(d=>DMAP[d]===k);if(r.chk[k]==='ok'||(dk&&docs[dk]==='ok'))c+=W[k]}
  return{id:r.id,name:r.name||r.email,email:r.email,ctry:r.country,plan:r.plan,exp:r.access_until?+new Date(r.access_until):null,member:r.member_until&&+new Date(r.member_until)>Date.now()?+new Date(r.member_until):null,badge:r.badge,blocked:r.blocked,phone:r.phone,date:new Date(r.created_at),last:Math.max(0,Math.floor((Date.now()-new Date(r.last_seen))/DAY)),level:r.level,dest:r.destination,done:r.done,prog:avail?Math.min(100,Math.round(r.done/avail*100)):0,cand:rank>=2?c:null,docsOk:r.docs_ok,docsTot:r.docs_total}});
 const byId=Object.fromEntries(STUD.map(s=>[s.id,s]));
 S.rawOrders=od.data||[];buildSales();
 const seen=new Set();S.odocs=(dc.data||[]).filter(x=>{const k=x.user_id+'|'+x.item;if(seen.has(k))return false;seen.add(k);return true}).map(x=>({id:x.id,who:byId[x.user_id]?.name||'Aluno',name:(DOCT.find(d=>d[0]===x.item)||[0,x.item])[1],st:x.status,file:x.file_name,path:x.path,ag:x.agent_note,note:x.admin_note,t:+new Date(x.created_at)}));
 S.cp=(cp.data||[]).map(x=>({code:x.code,pct:x.pct,uses:x.uses,on:x.active}));
 S.mc=mc.data||[];S.reqs=rq.data||[];
 S.mem=STUD.filter(s=>(s.plan&&planRank(s.plan)>=1&&(!s.exp||s.exp>Date.now()))||s.member).map(s=>({id:s.id,name:s.name,plan:s.plan,ctry:s.ctry,role:s.badge,sus:s.blocked}))}
function buildSales(){const fx=SET.fx||{MZN:1};const byId=Object.fromEntries(STUD.map(s=>[s.id,s]));SALES=(S.rawOrders||[]).map(o=>({id:o.id,uid:o.user_id,ref:o.ref,date:new Date(o.created_at),name:byId[o.user_id]?.name||'Aluno',ctry:byId[o.user_id]?.ctry||'',plan:o.plan,kind:o.kind,val:Math.round(+o.amount*(fx[o.currency]??0)),valTxt:fmtCur(o.amount,o.currency),pay:o.method,phone:o.phone,coupon:o.coupon,proof:o.proof_path,st:{pending:'Pendente',paid:'Pago',cancelled:'Cancelado'}[o.status]}))}

/* Gravar */
async function saveSet(key,value){await dbx(sb.from('settings').upsert({key,value,updated_at:new Date().toISOString()}))}
async function saveProf(){try{await dbx(sb.from('profiles').update({country:S.prof.origin,level:S.prof.level,destination:S.prof.dest,start_term:S.prof.start,onboarded:true}).eq('id',S.uid));paintMe()}catch(e){toast(cleanErr(e))}}
let stT;function saveState(){if(!S.uid)return;clearTimeout(stT);stT=setTimeout(()=>sb.from('profiles').update({state:{annSeen:S.annSeen||[],remind:S.remind||[],mini:!!S.mini,qa:S.qa||{}}}).eq('id',S.uid).then(r=>{if(r.error)console.warn(r.error)}),600)}
function saveQuiz(mid,ok){saveState();if(S.isAdmin)return;sb.from('quiz_results').upsert({user_id:S.uid,module_id:mid,score:ok?1:0,total:1,created_at:new Date().toISOString()}).then(r=>{if(r.error)console.warn(r.error)})}
async function saveChk(k){try{if(S.chk[k])await dbx(sb.from('checklist').upsert({user_id:S.uid,item:k,status:S.chk[k],updated_at:new Date().toISOString()}));else await dbx(sb.from('checklist').delete().eq('user_id',S.uid).eq('item',k))}catch(e){toast(cleanErr(e))}}
async function saveDone(code,done){S.days=[...(S.days||[]),new Date()];if(S.isAdmin)return;try{await dbx(sb.from('progress').upsert({user_id:S.uid,lesson_code:code,done,position:Math.round(S.pos[code]||0),updated_at:new Date().toISOString()}))}catch(e){toast('O progresso não foi guardado: '+cleanErr(e))}}
function savePos(code){if(S.isAdmin||!S.uid)return;sb.from('progress').upsert({user_id:S.uid,lesson_code:code,done:S.done.includes(code),position:Math.round(S.pos[code]||0),updated_at:new Date().toISOString()}).then(()=>{})}
const ntT={};function saveNote(code){clearTimeout(ntT[code]);ntT[code]=setTimeout(()=>sb.from('notes').upsert({user_id:S.uid,lesson_code:code,body:S.notes[code]||'',updated_at:new Date().toISOString()}).then(r=>{if(r.error)toast('As notas não foram guardadas: '+cleanErr(r.error))}),800)}

/* Ficheiros */
const URLC={};
async function signed(bucket,path,dl){const k=bucket+'|'+path+'|'+(dl||'');const c=URLC[k];if(c&&c.exp>Date.now())return c.url;const{data,error}=await sb.storage.from(bucket).createSignedUrl(path,3600,dl?{download:dl}:undefined);if(error)throw error;URLC[k]={url:data.signedUrl,exp:Date.now()+50*60e3};return data.signedUrl}
async function openSigned(bucket,path){if(!path){toast('Ficheiro não encontrado.');return}const w=window.open('','_blank');try{const u=await signed(bucket,path);if(w)w.location=u;else location.href=u}catch(e){w?.close();throw e}}
async function download(code){const p=LES[code]?.mat;if(!p){toast('O material desta aula ainda não está disponível.');return}try{const u=await signed('materials',p,p.split('/').pop());const a=document.createElement('a');a.href=u;a.rel='noopener';document.body.appendChild(a);a.click();a.remove()}catch(e){toast(cleanErr(e))}}
async function mountVideo(){const v=$('vid');if(!v||v.dataset.ready)return;v.dataset.ready='1';const code=v.dataset.code;
 try{const u=await signed('videos',LES[code].video);if($('vid')!==v)return;v.preload=S.pref.saver?'none':'metadata';v.src=u;v.addEventListener('loadedmetadata',()=>{const p=S.pos[code]||0;if(p>3&&p<v.duration-5)v.currentTime=p},{once:true})}
 catch(e){v.outerHTML='<div class="novid"><b>Não foi possível abrir o vídeo</b><span>'+esc(cleanErr(e))+'</span></div>';return}
 let last=0;v.addEventListener('timeupdate',()=>{S.pos[code]=v.currentTime;if(Math.abs(v.currentTime-last)>15){last=v.currentTime;savePos(code)}});
 v.addEventListener('pause',()=>savePos(code));
 v.addEventListener('ended',()=>{if(!S.done.includes(code)){S.done=[...S.done,code];saveDone(code,true);toast('Aula concluída.');rerender()}});
 v.addEventListener('contextmenu',e=>e.preventDefault())}
async function uploadMedia(bucket,code,mod,file,onp){const ext=(file.name.split('.').pop()||'bin').toLowerCase().replace(/[^a-z0-9]/g,'');const safe=file.name.normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^A-Za-z0-9._-]+/g,'-').slice(-80);
 const path=bucket==='videos'?`${mod}/${code}.${ext}`:`${mod}/${code}/${safe}`;
 const{data:{session}}=await sb.auth.getSession();
 await new Promise((res,rej)=>{const x=new XMLHttpRequest();x.open('POST',`${SB_URL}/storage/v1/object/${bucket}/${path.split('/').map(encodeURIComponent).join('/')}`);x.setRequestHeader('Authorization','Bearer '+session.access_token);x.setRequestHeader('apikey',SB_KEY);x.setRequestHeader('x-upsert','true');x.setRequestHeader('Content-Type',file.type||'application/octet-stream');x.upload.onprogress=e=>{if(e.lengthComputable)onp?.(e.loaded/e.total)};x.onload=()=>x.status<300?res():rej(new Error((()=>{try{return JSON.parse(x.responseText).message}catch(_){return'Falha no envio ('+x.status+')'}})()));x.onerror=()=>rej(new Error('Sem ligação'));x.send(file)});
 const old=bucket==='videos'?LES[code]?.video:LES[code]?.mat;if(old&&old!==path)sb.storage.from(bucket).remove([old]).then(()=>{});
 await dbx(sb.from('lessons').update(bucket==='videos'?{video_path:path,updated_at:new Date().toISOString()}:{material_path:path,sheet:/\.(xlsx|xls|csv)$/i.test(file.name),updated_at:new Date().toISOString()}).eq('code',code));
 Object.keys(URLC).forEach(k=>{if(k.includes(path))delete URLC[k]})}
async function uploadDoc(item,f){if(!S.pref.consent){toast('Ativa "Guardar os meus documentos" em Conta para enviares documentos.');return}if(f.size>15*1048576){toast('O ficheiro tem mais de 15 MB. Comprime-o ou envia em PDF.');return}
 const x=S.docs.find(y=>y.id===item);const ext=(f.name.split('.').pop()||'pdf').toLowerCase().replace(/[^a-z0-9]/g,'');const path=`${S.uid}/${item}-${Date.now()}.${ext}`;
 x.file=f.name;x.st='rev';x.note='';x.ag='A enviar o documento…';rerender();
 try{await dbx(sb.storage.from('documents').upload(path,f,{contentType:f.type||undefined}));const{data}=await dbx(sb.from('documents').insert({user_id:S.uid,item,file_name:f.name.slice(0,140),path,size_bytes:f.size,mime:f.type||null}).select().single());
  x.path=path;x.docId=data.id;x.ag='O agente está a analisar o documento…';rerender();
  const r=await sb.functions.invoke('agent',{body:{mode:'check',id:data.id}});x.ag=r.data?.note||'Documento recebido. A equipa CloseStone vai confirmar.';const k=DMAP[item];if(k&&!S.chk[k])S.chk[k]='rev';rerender()}
 catch(e){x.st='none';x.file='';x.ag='';toast('O documento não foi enviado: '+cleanErr(e));rerender()}}
async function askAgent(v){S.asking=true;S.msgs.push(['me',v]);S.msgs.push(['bot','…']);renderAluno();
 try{const{data,error}=await sb.functions.invoke('agent',{body:{mode:'chat',q:v,history:S.msgs.slice(0,-2).slice(-8)}});if(error)throw error;S.msgs[S.msgs.length-1]=['bot',data.answer||data.error||'Não consegui responder agora.']}
 catch(e){S.msgs[S.msgs.length-1]=['bot','Não consegui responder agora. Tenta outra vez daqui a pouco ou pergunta na comunidade.']}
 S.asking=false;if(location.hash==='#aluno'&&S.sTab==='dossie')renderAluno()}

/* Admin: conteúdos e vendas */
async function togglePub(code){try{await dbx(sb.from('lessons').update({published:!(LES[code]?.pub!==false)}).eq('code',code));await loadContent();toast(LES[code].pub?'Aula '+code+' publicada.':'Aula '+code+' oculta para os alunos.');rerender()}catch(e){toast(cleanErr(e))}}
async function delLesson(code){if(!confirm('Apagar a aula '+code+', o vídeo e o material? O progresso dos alunos nesta aula também é apagado.'))return;try{const L=LES[code];if(L?.video)await sb.storage.from('videos').remove([L.video]);if(L?.mat)await sb.storage.from('materials').remove([L.mat]);await dbx(sb.from('lessons').delete().eq('code',code));await loadContent();toast('Aula '+code+' apagada.');rerender()}catch(e){toast(cleanErr(e))}}
function printCert(){const c=document.querySelector('#certIn .certp');if(!c)return;const w=window.open('','_blank');if(!w){toast('Permite janelas novas para descarregar o certificado.');return}w.document.write('<!DOCTYPE html><html lang="pt-PT"><head><meta charset="utf-8"><title>Certificado CloseStone</title>'+[...document.querySelectorAll('link[rel=stylesheet],style')].map(s=>s.outerHTML).join('')+'<style>body{background:#fff;margin:0;padding:24px}@page{size:A4 landscape;margin:12mm}</style></head><body>'+c.outerHTML+'</body></html>');w.document.close();w.focus();setTimeout(()=>w.print(),600)}
function openManual(){if(!STUD.length){toast('Ainda não há alunos com conta.');return}$('coIn').innerHTML=`<div class="ch"><h2>Registar venda manual</h2><button type="button" class="btn gh sm" data-close="co">Fechar</button></div><form class="cp" id="manForm" style="display:grid;gap:10px"><label class="lbl" for="manS" style="margin:0">Aluno</label><select class="in" id="manS" required>${STUD.map((s,i)=>`<option value="${i}">${esc(s.name)} · ${esc(s.email)}</option>`).join('')}</select><label class="lbl" for="manP" style="margin:0">Plano</label><select class="in" id="manP">${[...PLANS,'Membro CloseStone'].map(p=>`<option>${p}</option>`).join('')}</select><div style="display:grid;grid-template-columns:1fr 1fr;gap:10px"><div><label class="lbl" for="manV" style="margin-top:0">Valor</label><input class="in num" id="manV" type="number" min="0" required></div><div><label class="lbl" for="manC" style="margin-top:0">Moeda</label><select class="in" id="manC"><option>MZN</option><option>AOA</option><option>BRL</option><option>EUR</option></select></div></div><label class="lbl" for="manM" style="margin:0">Forma de pagamento</label><input class="in" id="manM" value="Transferência"><p class="sm muted" style="margin:0">Fica registado como pago e o plano é ativado por 12 meses.</p><button class="btn or" type="submit">Registar e ativar</button></form>`;$('co').classList.add('on')}
async function manualSale(){const s=STUD[+$('manS').value];const plan=$('manP').value,cur=$('manC').value,v=+$('manV').value||0;const C={MZN:'MZ',AOA:'AO',BRL:'BR',EUR:'EU'}[cur];const{data}=await dbx(sb.from('orders').insert({user_id:s.id,plan,kind:plan==='Membro CloseStone'?'membro':'manual',country:C,currency:cur,base:v,amount:v,method:$('manM').value.trim()||'Manual'}).select().single());await dbx(sb.from('orders').update({status:'paid'}).eq('id',data.id));$('co').classList.remove('on');toast('Venda registada e plano ativado para '+s.name+'.');await loadAdmin();rerender()}

/* Arranque */
let BOOTED=false;
sb.auth.onAuthStateChange((ev,ses)=>{
 if(ev==='PASSWORD_RECOVERY'){S.uid=null;history.replaceState(null,'','#entrar');show();lgMode('newpw');return}
 if(ev==='SIGNED_IN'&&ses&&BOOTED&&!S.uid&&LM!=='newpw'){setTimeout(async()=>{try{await loadAll();paintMe();location.hash=S.isAdmin?'admin':'aluno';show()}catch(e){toast(cleanErr(e))}},0)}});
async function boot(){
 try{const{data:{session}}=await sb.auth.getSession();
  if(session&&!REC){await loadAll();paintMe()}
  if(/access_token|error_description|type=/.test(location.hash))history.replaceState(null,'','#'+(S.uid?(S.isAdmin?'admin':'aluno'):'entrar'));
 }catch(e){console.error(e);toast('Não foi possível carregar os teus dados: '+cleanErr(e))}
 addEventListener('hashchange',show);
 show();if(REC){$('entrar').style.display='';lgMode('newpw')}
 BOOTED=true;$('boot').classList.add('off');setTimeout(()=>$('boot').remove(),400)}
boot();
'''
RF("addEventListener('hashchange',show);\nconst start=d=>", "\n}\n</script>", DATA)
