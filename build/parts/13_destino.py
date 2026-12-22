# Textos que dependem do destino escolhido pelo aluno (Portugal, Espanha, França, Canadá)
R("function canPost(){", "const dstN=()=>(S.prof&&S.prof.dest)||'Portugal';\nfunction canPost(){")
R("<p>Grupos por destino, veteranos que já estão em Portugal e descontos de parceiros.</p>",
  "<p>Grupos por destino, veteranos que já estão em ${esc(dstN())} e descontos de parceiros.</p>", count=0)
R("['Veteranos','Perguntas diretas a alunos que já estão em Portugal.']",
  "['Veteranos','Perguntas diretas a alunos que já estão em '+dstN()+'.']")
R('<h2>Veteranos</h2><span class="sm muted">já em Portugal</span>',
  '<h2>Veteranos</h2><span class="sm muted">já em ${esc(dstN())}</span>')
# O Membro CloseStone (euros, vida em Portugal) só faz sentido para quem vai para Portugal
R('<div class="card memb">', '<div class="card memb" ${dstN()!==\'Portugal\'?\'style="display:none"\':\'\'}>')
