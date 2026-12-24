// Assistente CloseStone: plano personalizado, estratégia de candidatura, CV e carta.
// Usa a ANTHROPIC_API_KEY guardada nos segredos do Supabase.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "npm:@supabase/supabase-js@2";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (b: unknown, s = 200) =>
  new Response(JSON.stringify(b), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });

const KEY = Deno.env.get("ANTHROPIC_API_KEY") ?? "";
const MODEL = Deno.env.get("ASSIST_MODEL") ?? "claude-sonnet-5-5";
const LIMIT = Number(Deno.env.get("ASSIST_LIMIT") ?? "40"); // gerações por 30 dias

const BASE = `És o Assistente CloseStone, um consultor académico sénior que ajuda estudantes (sobretudo de Moçambique, Angola, Cabo Verde, Guiné-Bissau e Brasil) a estudar fora: licenciatura, mestrado, doutoramento, bolsas, intercâmbio e estágios, com foco em Portugal, Espanha, França e Canadá, mas aberto a outros destinos se o perfil o justificar.
Regras:
- Escreves sempre em português de Portugal, claro, direto e encorajador, como um mentor experiente. Tratas o aluno por "tu".
- Nunca inventes prazos, valores, taxas, notas de corte nem regras específicas. Quando forem precisos, diz onde confirmar (edital da universidade, DGES, Campus France, UNEDasiss, IRCC, consulado, site da bolsa).
- Só referes universidades, programas e bolsas que existem de facto e são conhecidos; quando não tiveres certeza, descreve o tipo de instituição em vez de dar um nome.
- Nunca prometas admissão, bolsa ou visto. Não incentives a alterar ou omitir informação em documentos.
- Nunca inventes factos sobre o aluno (notas, empregos, prémios). Se faltar informação, usa marcadores entre parênteses retos, por exemplo [nome da escola], para o aluno completar.
- Respondes APENAS com um objeto JSON válido, sem texto antes nem depois, sem blocos de código.`;

const MODS = `Módulos do curso CloseStone que podes recomendar: M0 Começar aqui; M1 Planear (nível, curso e universidade, orçamento, calendário invertido, fontes oficiais); M2 Documentos no teu país (legalização, apostila, traduções, pagamentos); M3 Portugal licenciatura (concurso especial, edital, nota, candidatura); M4 Portugal mestrado (reconhecimento do grau, CV, carta de motivação, referências); M4B Portugal doutoramento (orientador, pré-projeto, bolsas FCT); M5 Visto e chegada a Portugal; VP Vida em Portugal; ES Caminho Espanha; FR Caminho França; CA Caminho Canadá.`;

const SPEC: Record<string, string> = {
  plan: `Cria o PLANO PERSONALIZADO do aluno. JSON com esta forma:
{"titulo":"frase curta com o objetivo, ex.: Mestrado em Ciência de Dados em Portugal, setembro de 2027",
 "resumo":"3 a 4 frases: onde o aluno está, o caminho recomendado e porquê",
 "pontos_fortes":["..."], "a_reforcar":["o que melhorar e como"],
 "destino":{"principal":"país","porque":"...","alternativas":[{"pais":"...","porque":"..."}]},
 "calendario":[{"quando":"ex.: Janeiro a março de 2027","foco":"título curto","tarefas":["..."]}],
 "esta_semana":["3 a 5 ações concretas para começar já"],
 "orcamento":{"nota":"como pensar o orçamento sem inventar valores","itens":["propinas","alojamento","..."]},
 "modulos":[{"codigo":"M1","porque":"..."}],
 "mensagem_final":"uma frase motivadora e realista"}
O calendário deve ir de hoje até ao início das aulas, com 5 a 8 etapas, por ordem.`,
  strategy: `Cria a ESTRATÉGIA DE CANDIDATURA do aluno. JSON com esta forma:
{"abordagem":"2 a 3 frases sobre a estratégia geral",
 "alvos":[{"nivel":"Ambicioso|Realista|Seguro","opcoes":["universidade ou programa concreto e real, com cidade"],"porque":"..."}],
 "documentos":[{"documento":"...","dica":"como o preparar bem para este perfil"}],
 "bolsas":[{"nome":"programa real ou tipo de bolsa","para_quem":"...","onde_ver":"site ou entidade oficial"}],
 "destacar":["como o aluno se pode destacar na candidatura"],
 "erros_evitar":["..."],
 "proximos_passos":["..."],
 "aviso":"lembrete curto para confirmar requisitos e prazos no edital de cada universidade"}
Dá 3 níveis (Ambicioso, Realista, Seguro), cada um com 2 a 4 opções.`,
  cv: `Escreve o CV do aluno no estilo europeu (Europass), em português de Portugal, pronto a usar numa candidatura académica. Usa SÓ os factos dados; onde faltar, usa [marcadores]. JSON com esta forma:
{"nome":"...","titulo":"linha curta, ex.: Licenciado em Economia | Candidato a mestrado em Finanças",
 "contacto":{"email":"...","telefone":"...","cidade":"..."},
 "resumo":"perfil de 3 a 4 linhas",
 "formacao":[{"periodo":"...","curso":"...","instituicao":"...","detalhes":["média, disciplinas, projeto final, se dados"]}],
 "experiencia":[{"periodo":"...","funcao":"...","entidade":"...","pontos":["resultado concreto começando por um verbo"]}],
 "competencias":["..."],"linguas":[{"lingua":"...","nivel":"ex.: Nativo, C1, B2"}],
 "extras":["voluntariado, prémios, certificações, se dados"],
 "dicas":["3 dicas para melhorar este CV"]}`,
  letter: `Escreve a CARTA pedida (carta de motivação para candidatura académica, ou carta de apresentação para estágio ou emprego), em português de Portugal, com 300 a 450 palavras, concreta e pessoal. Estrutura: quem és, porquê este curso ou posição, porquê esta instituição, o que trazes, o que queres fazer depois. Usa SÓ os factos dados; onde faltar, usa [marcadores]. JSON com esta forma:
{"tipo":"Carta de motivação|Carta de apresentação","destinatario":"ex.: Comissão de Coordenação do Mestrado em ...","assunto":"...",
 "saudacao":"Exmos. Senhores,","paragrafos":["..."],"despedida":"Com os melhores cumprimentos,","assinatura":"nome do aluno",
 "dicas":["3 dicas para personalizar e melhorar a carta"]}`,
};

async function claude(system: string, user: string, max: number) {
  const r = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "x-api-key": KEY, "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({ model: MODEL, max_tokens: max, system, messages: [{ role: "user", content: user }] }),
  });
  if (!r.ok) throw new Error("IA indisponível (" + r.status + "). Tenta daqui a pouco.");
  const d = await r.json();
  return (d.content ?? []).map((c: { text?: string }) => c.text ?? "").join("").trim();
}

function parse(t: string) {
  const i = t.indexOf("{"), j = t.lastIndexOf("}");
  if (i < 0 || j < i) throw new Error("sem JSON");
  return JSON.parse(t.slice(i, j + 1));
}

const clip = (v: unknown, n = 1500) => String(v ?? "").slice(0, n);

function profileText(prof: Record<string, unknown>, it: Record<string, unknown>) {
  const L = [
    ["Nome", it.nome || prof.name], ["País de origem", it.pais || prof.country], ["Cidade", it.cidade],
    ["Nível que quer estudar", it.nivel || prof.level], ["Destino preferido", it.destino || prof.destination],
    ["Quando quer começar", it.inicio || prof.start_term], ["Área ou curso pretendido", it.area],
    ["Formação atual", it.formacao], ["Média ou notas", it.media], ["Línguas e níveis", it.linguas],
    ["Experiência (trabalho, estágios, voluntariado, projetos)", it.experiencia],
    ["Competências", it.competencias], ["Orçamento anual aproximado", it.orcamento],
    ["Interesse em bolsa", it.bolsa], ["Objetivo de carreira", it.objetivo], ["Outras notas", it.notas],
    ["E-mail", it.email || prof.email], ["Telefone", it.telefone || prof.phone],
  ].filter(([, v]) => v && String(v).trim());
  return L.map(([k, v]) => `${k}: ${clip(v)}`).join("\n");
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  try {
    const auth = req.headers.get("Authorization") ?? "";
    const url = Deno.env.get("SUPABASE_URL")!;
    const user = createClient(url, Deno.env.get("SUPABASE_ANON_KEY")!, { global: { headers: { Authorization: auth } } });
    const admin = createClient(url, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    const { data: u } = await user.auth.getUser();
    if (!u?.user) return json({ error: "Inicia sessão" }, 401);
    const uid = u.user.id;
    const { data: ok } = await admin.rpc("has_assistant", { uid });
    if (!ok) return json({ error: "O Assistente IA está incluído no plano Método + Assistente IA e no Dossiê Pronto." }, 403);
    const { data: prof } = await admin.from("profiles").select("*").eq("id", uid).single();

    const body = await req.json();
    const kind = String(body.kind ?? "");
    if (!SPEC[kind]) return json({ error: "Pedido inválido" }, 400);
    if (!KEY) return json({ error: "O assistente ainda não está ligado à IA. Fala com a equipa CloseStone." }, 503);

    if (prof?.role !== "admin") {
      const since = new Date(Date.now() - 30 * 864e5).toISOString();
      const { count } = await admin.from("assistant_log").select("id", { count: "exact", head: true }).eq("user_id", uid).gte("created_at", since);
      if ((count ?? 0) >= LIMIT) return json({ error: `Chegaste ao limite de ${LIMIT} gerações nos últimos 30 dias. Podes continuar a editar os teus documentos.` }, 429);
    }

    const it = (body.intake && typeof body.intake === "object") ? body.intake : {};
    const extra = (body.extra && typeof body.extra === "object") ? body.extra : {};
    const today = new Date().toLocaleDateString("pt-PT", { day: "numeric", month: "long", year: "numeric" });
    let ctx = `Data de hoje: ${today}.\n\nPERFIL DO ALUNO\n${profileText(prof ?? {}, it)}`;
    if (kind === "plan") ctx += `\n\n${MODS}`;
    if (kind === "strategy" && body.planSummary) ctx += `\n\nResumo do plano já definido: ${clip(body.planSummary, 800)}`;
    if (kind === "cv" && extra.cv_atual) ctx += `\n\nCV ou informação extra dada pelo aluno:\n${clip(extra.cv_atual, 5000)}`;
    if (kind === "letter") {
      ctx += `\n\nPEDIDO DA CARTA\nTipo: ${clip(extra.tipo || "Carta de motivação", 60)}\nInstituição ou empresa: ${clip(extra.instituicao, 200)}\nCurso, programa ou posição: ${clip(extra.programa, 200)}\nPontos a destacar: ${clip(extra.pontos, 1500)}`;
    }
    const max = kind === "letter" ? 2200 : 3800;
    let out;
    try { out = parse(await claude(BASE, `${ctx}\n\n${SPEC[kind]}`, max)); }
    catch { out = parse(await claude(BASE, `${ctx}\n\n${SPEC[kind]}\n\nATENÇÃO: responde só com o objeto JSON, completo e válido.`, max)); }

    await admin.from("assistant_docs").upsert({ user_id: uid, kind, content: out, updated_at: new Date().toISOString() });
    await admin.from("assistant_log").insert({ user_id: uid, kind });
    return json({ content: out });
  } catch (e) {
    return json({ error: (e as Error).message || "Não foi possível gerar agora." }, 500);
  }
});
