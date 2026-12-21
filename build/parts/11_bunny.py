# Bunny Stream: carregamento direto (TUS) no admin e reprodução assinada para o aluno
BUNNY_JS = r'''
/* ---------- Bunny Stream ---------- */
const loadScript=src=>new Promise((res,rej)=>{if(document.querySelector(`script[src="${src}"]`)){res();return}const s=document.createElement('script');s.src=src;s.onload=res;s.onerror=()=>rej(new Error('Não foi possível carregar '+src));document.head.appendChild(s)});
async function bunnyConfig(){try{const{data}=await sb.functions.invoke('video',{body:{mode:'config'}});S.bunny=!!data?.bunny}catch(_){S.bunny=false}}
async function uploadBunny(code,file,onp){
 const{data,error}=await sb.functions.invoke('video',{body:{mode:'create',code}});if(error||data?.error)throw new Error(data?.error||'Não foi possível preparar o envio para o Bunny.');
 await loadScript('https://cdn.jsdelivr.net/npm/tus-js-client@4.2.3/dist/tus.min.js');
 await new Promise((res,rej)=>{const up=new tus.Upload(file,{endpoint:'https://video.bunnycdn.com/tusupload',retryDelays:[0,3000,10000,30000],chunkSize:50*1048576,
  headers:{AuthorizationSignature:data.signature,AuthorizationExpire:String(data.expire),VideoId:data.guid,LibraryId:String(data.library)},
  metadata:{filetype:file.type||'video/mp4',title:code},onError:e=>rej(new Error('O envio falhou: '+(e?.message||e))),onProgress:(a,b)=>onp?.(a/b),onSuccess:res});up.start()});
 const r=await sb.functions.invoke('video',{body:{mode:'attach',code,guid:data.guid}});if(r.error||r.data?.error)throw new Error(r.data?.error||'O vídeo foi enviado mas não ficou ligado à aula.');
 toast('Vídeo enviado. O Bunny está a prepará-lo: fica pronto para os alunos em poucos minutos.')}
async function mountBunny(v,code){const box=v.parentElement;
 const{data,error}=await sb.functions.invoke('video',{body:{mode:'play',code}});
 if(error||!data?.src){v.outerHTML=`<div class="novid"><b>Não foi possível abrir o vídeo</b><span>${esc(data?.error||'Tenta outra vez daqui a pouco.')}</span></div>`;return}
 if($('vid')!==v)return;
 const f=document.createElement('iframe');f.id='bvid';f.src=data.src;f.title='Vídeo da aula';f.loading='lazy';f.allow='accelerometer;gyroscope;autoplay;encrypted-media;picture-in-picture;fullscreen';f.allowFullscreen=true;f.style.cssText='position:absolute;inset:0;width:100%;height:100%;border:0';v.replaceWith(f);
 try{await loadScript('https://assets.mediadelivery.net/playerjs/player-0.1.0.min.js');const pl=new playerjs.Player(f);let last=0;
  pl.on('ready',()=>{const p=S.pos[code]||0;if(p>3)pl.setCurrentTime(p);
   pl.on('timeupdate',d=>{S.pos[code]=d.seconds;if(Math.abs(d.seconds-last)>15){last=d.seconds;savePos(code)}});
   pl.on('pause',()=>savePos(code));
   pl.on('ended',()=>{if(!S.done.includes(code)){S.done=[...S.done,code];saveDone(code,true);toast('Aula concluída.');rerender()}})})}catch(_){}}
'''
R("async function uploadMedia(bucket,code,mod,file,onp){", BUNNY_JS + "\nasync function uploadMedia(bucket,code,mod,file,onp){")

# reprodução: vídeos do Bunny abrem no leitor do Bunny
R("async function mountVideo(){const v=$('vid');if(!v||v.dataset.ready)return;v.dataset.ready='1';const code=v.dataset.code;",
  "async function mountVideo(){const v=$('vid');if(!v||v.dataset.ready)return;v.dataset.ready='1';const code=v.dataset.code;if(String(LES[code]?.video||'').startsWith('bunny:'))return mountBunny(v,code);")

# admin: carregar vídeo de uma aula
R("""const kind=t.dataset.uv?'videos':'materials';if(f.size>50*1048576){toast('O ficheiro tem mais de 50 MB, o limite do plano gratuito do Supabase.');return}const st=$('ups-'+code);const mid=LES[code].mod;await uploadMedia(kind,code,mid,f,p=>{if(st)st.textContent=' · a carregar '+Math.round(p*100)+'%'});""",
  """const kind=t.dataset.uv?'videos':'materials';const viaB=kind==='videos'&&S.bunny;if(!viaB&&f.size>50*1048576){toast('O ficheiro tem mais de 50 MB, o limite do Supabase gratuito. Liga o Bunny Stream para vídeos maiores.');return}const st=$('ups-'+code);const mid=LES[code].mod;const cb=p=>{if(st)st.textContent=' · a carregar '+Math.round(p*100)+'%'};if(viaB)await uploadBunny(code,f,cb);else await uploadMedia(kind,code,mid,f,cb);""")
# admin: nova aula com vídeo
R(""" if(vid&&vid.size>50*1048576){toast('O vídeo tem mais de 50 MB. Comprime-o ou usa um serviço de vídeo (ver nota em Conteúdos).');return}""",
  """ if(vid&&!S.bunny&&vid.size>50*1048576){toast('O vídeo tem mais de 50 MB, o limite do Supabase gratuito. Liga o Bunny Stream para vídeos maiores.');return}""")
R(""" try{if(vid)await uploadMedia('videos',code,mod,vid,p=>{""", """ try{if(vid&&S.bunny)await uploadBunny(code,vid,p=>{bar.style.width=(5+p*(mat?.7:.95))+'%';$('upTxt').textContent='A enviar o vídeo para o Bunny… '+Math.round(p*100)+'%'});else if(vid)await uploadMedia('videos',code,mod,vid,p=>{""")
# apagar aula: apagar também no Bunny
R("""if(L?.video)await sb.storage.from('videos').remove([L.video]);""", """if(L?.video){if(String(L.video).startsWith('bunny:'))await sb.functions.invoke('video',{body:{mode:'delete',guid:L.video.slice(6)}});else await sb.storage.from('videos').remove([L.video])}""")
# saber se o Bunny está ligado (só admin precisa)
R(" if(S.isAdmin)await loadAdmin();\n sb.rpc('touch')", " if(S.isAdmin){await loadAdmin();await bunnyConfig()}\n sb.rpc('touch')")
# texto do formulário de nova aula
R('<div>MP4 até 50 MB<br><input id="upVid" type="file" accept="video/mp4,video/webm"></div>', '<div>MP4 · até 50 MB, ou sem limite com o Bunny<br><input id="upVid" type="file" accept="video/*"></div>')
# aviso em Conteúdos sobre o estado do Bunny
R("""Carrega vídeos e materiais em cada aula, edita, reordena e publica.</p>""", """Carrega vídeos e materiais em cada aula, edita, reordena e publica.</p>${S.bunny?'<p class="sm" style="margin:6px 0 0;color:var(--ok)">Vídeos via Bunny Stream: sem limite de tamanho e com links protegidos.</p>':'<p class="sm muted" style="margin:6px 0 0">Vídeos até 50 MB. Liga o Bunny Stream para aulas mais longas.</p>'}""")
R("""<input type="file" accept="video/mp4,video/webm" data-uv=""", """<input type="file" accept="video/*" data-uv=""")
