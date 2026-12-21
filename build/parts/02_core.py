# Dados: módulos, alunos e vendas vêm da base de dados
RF('const MODS=[', 'const CHECK=', 'let MODS=[];let LES={};\n')
RF('const STUD=FIRST.map(', 'function planRank(p)', 'let STUD=[];\n')
RF('const SALES=STUD.map(', 'const dstr=', 'let SALES=[];\n')
R('const today=new Date();', 'let today=new Date();')

RF('let S={role:', 'const unlocked=', r'''let S={role:'aluno',plan:null,exp:null,sTab:'painel',aTab:'geral',mod:null,lesson:null,ltab:'resumo',done:[],chk:{},open:['M3'],added:[],removed:[],q:'',fp:'',fc:'',fm:'',msgs:[],pl:{on:false,spd:1,q:'720p',cc:false},pos:{},notes:{},rg:30,prices:{'Primeiro Passo':499,'Método CloseStone':1990,'Dossiê Pronto':4490},prot:{wm:true,dl:true,dev:'2',hls:true},payc:{mpesa:true,mc:true,hot:false},orders:[],reqs:[],mc:[]};
''')
R("const unlocked=m=>m.id==='VP'?(planRank(S.plan)>=2||!!S.member):planRank(S.plan)>=m.min;\nconst hasAgent=()=>planRank(S.plan)>=2;",
  "const myRank=()=>(S.plan&&(!S.exp||S.exp>Date.now()))?planRank(S.plan):-1;\nconst unlocked=m=>m.id==='VP'?(myRank()>=2||!!S.member):myRank()>=m.min;\nconst hasAgent=()=>myRank()>=2;")
RF('const modLes=m=>', 'const allLes=', "const modLes=m=>m.les.filter(l=>LES[l[0]]?.pub!==false);\n")
R("const demoSel=()=>`<label", "const demoSel=()=>!S.isAdmin?'':`<label")
R("const rk=()=>planRank(S.plan);", "const rk=()=>myRank();")

# Inicialização das extensões: tudo vazio até carregar da base de dados
R("if(S.prices&&S.prices['Método CloseStone']===2000){S.prices['Método CloseStone']=1990;S.prices['Dossiê Pronto']=4490}\n", "")
R("if(!S.exp)S.exp=Date.now()+41*DAY;\n", "")
RF("if(!S.cp)S.cp=[", "if(!S.pref)", r'''if(!S.cp)S.cp=[];
if(!S.ann)S.ann=[];
const DOCT=[['cert','Certificado de habilitações com notas'],['leg','Legalização ou apostila do certificado'],['pass','Passaporte'],['decl','Declaração de estudante internacional'],['carta','Carta de motivação'],['cv','CV no formato europeu'],['crim','Registo criminal (para o visto)']];
if(!S.docs)S.docs=DOCT.map(([id,name])=>({id,name,st:'none'}));
if(!S.odocs)S.odocs=[];
''')
R("STUD.forEach((s,i)=>{s.exp=Date.now()+(((i*37)%330)+3)*DAY});\n", "")
R("const PT={AO:", "let PT={AO:")
R("const MEMBRO=69;", "let MEMBRO=69;let SET={};")
R("const LEGAL={", "const meth=c=>METH[c].filter(([m])=>SET.methods?.[c]?.[m]!==false);\nconst LEGAL={")
R('<p class="sm muted">Modelo de exemplo, a rever por um jurista antes do lançamento.</p>', '')
