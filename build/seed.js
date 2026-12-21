const fs=require('fs');const h=fs.readFileSync('index.html','utf8');
const grab=(name)=>{const i=h.indexOf('const '+name+'=');let j=h.indexOf('[',i),d=0,k=j;for(;k<h.length;k++){if(h[k]==='[')d++;else if(h[k]===']'){d--;if(!d)break}}return eval(h.slice(j,k+1))};
const MODS=grab('MODS');
const q=s=>"'"+String(s).replace(/'/g,"''")+"'";
let sql='';
MODS.forEach((m,i)=>{sql+=`insert into public.modules(id,name,label,min_plan,alt,sort) values(${q(m.id)},${q(m.name)},${q(m.n)},${m.min},${!!m.alt},${i});\n`;
 m.les.forEach((l,j)=>{sql+=`insert into public.lessons(code,module_id,title,minutes,material,sheet,sort) values(${q(l[0])},${q(m.id)},${q(l[1])},${l[2]},${q(l[3])},${l[4]==='x'},${j});\n`})});
const g=[['g1','Geral','Apresenta-te e tira dúvidas gerais',1],['g2','FEP · Porto 2027','Candidatos à Faculdade de Economia do Porto',1],['g3','Lisboa · mestrado','Mestrados nas universidades de Lisboa',1],['g4','Doutoramento','Orientadores, pré-projetos e bolsas',1],['g5','Brasil → Portugal','ENEM, apostila e visto para brasileiros',1],['g6','Casa e quartos','Procurar quarto e colegas de casa',1],['g7','Veteranos','Perguntas diretas a quem já está em Portugal',2]];
g.forEach((x,i)=>sql+=`insert into public.groups(id,name,descr,min_plan,sort) values(${q(x[0])},${q(x[1])},${q(x[2])},${x[3]},${i});\n`);
const set={
 admin_emails:["edson.j.litsur@gmail.com"],
 prices:{MZ:{'Primeiro Passo':499,'Método CloseStone':1990,'Dossiê Pronto':4490},AO:{'Primeiro Passo':6900,'Método CloseStone':26900,'Dossiê Pronto':59900},BR:{'Primeiro Passo':147,'Método CloseStone':297,'Dossiê Pronto':597},EU:{'Membro CloseStone':69}},
 methods:{MZ:{'M-Pesa':true,'e-Mola':true},AO:{'Multicaixa Express':true,'Referência Multicaixa':true},BR:{'Pix':true,'Cartão em parcelas':true},EU:{'MB Way':true,'Multibanco':true,'Cartão':false}},
 payment_info:{'M-Pesa':'Envia para o número M-Pesa da CloseStone: (definir em Definições). Na referência escreve o código do pedido.','e-Mola':'Envia para o número e-Mola da CloseStone: (definir em Definições). Na referência escreve o código do pedido.','Multicaixa Express':'Envia por Multicaixa Express para: (definir em Definições). Na descrição escreve o código do pedido.','Referência Multicaixa':'Paga por transferência para o IBAN: (definir em Definições). No descritivo escreve o código do pedido.','Pix':'Recebes o link de pagamento da Hotmart por e-mail.','Cartão em parcelas':'Recebes o link de pagamento da Hotmart por e-mail.','MB Way':'Envia por MB Way para: (definir em Definições). Na mensagem escreve o código do pedido.','Multibanco':'Transferência para o IBAN: (definir em Definições). No descritivo escreve o código do pedido.','Cartão':'Recebes o link de pagamento por e-mail.'},
 protection:{wm:true,dl:true,dev:'2',hls:true},
 community:{partners:[{id:'pa1',name:'Tradutores parceiros',cat:'Tradução certificada',offer:'15% em traduções',code:'CLOSE15',on:true},{id:'pa2',name:'Seguro de saúde parceiro',cat:'Seguro',offer:'1.º mês grátis',code:'CSSEGURO',on:true},{id:'pa3',name:'Residências parceiras',cat:'Alojamento',offer:'Sem taxa de reserva',code:'CSCASA',on:true}],sess:[],cset:{post:true,approve:false,links:false},rules:'Respeita todos os membros.\nNão partilhes documentos pessoais nem moradas.\nNada de vendas ou serviços sem autorização da equipa.\nConfirma sempre prazos e requisitos nas fontes oficiais.'}
};
for(const k in set)sql+=`insert into public.settings(key,value) values(${q(k)},${q(JSON.stringify(set[k]))}::jsonb);\n`;
sql+=`insert into public.coupons(code,pct) values('LANCAMENTO',20),('CLOSESTONE10',10);\n`;
sql+=`insert into public.announcements(title,body) values('Bem-vindo à CloseStone','Começa pelo Módulo 0 e define o teu percurso no painel.');\n`;
sql+=`drop policy settings_read on public.settings;\ncreate policy settings_read on public.settings for select to authenticated using (key in ('prices','methods','protection','payment_info','community') or public.is_admin());\n`;
fs.writeFileSync('sql/003_seed.sql',sql);console.log(MODS.length,MODS.reduce((a,m)=>a+m.les.length,0),sql.length);
