// Agente CloseStone: responde a perguntas e faz a pré-verificação de documentos.
// Sem ANTHROPIC_API_KEY faz verificações básicas; com a chave lê o documento com IA.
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
const MODEL = Deno.env.get("AGENT_MODEL") ?? "claude-haiku-5-5";

const ITEMS: Record<string, string> = {
  cert: "Certificado de habilitações (12.ª classe, diploma ou histórico) com notas",
  leg: "Legalização ou apostila do certificado",
  pass: "Passaporte (página de identificação)",
  decl: "Declaração de estudante internacional assinada",
  carta: "Carta de motivação",
  cv: "CV no formato europeu (Europass)",
  crim: "Registo criminal para o visto",
};

const SYSTEM = `És o agente de candidatura da CloseStone, uma consultoria que ajuda estudantes de Moçambique, Angola e Brasil a estudar em Portugal (e também Espanha, França e Canadá).
Responde sempre em português de Portugal, de forma curta, concreta e calorosa (máximo 120 palavras).
Ajuda a organizar a candidatura: documentos, legalização, prazos, carta de motivação, CV, visto e chegada.
Nunca inventes prazos, taxas ou regras específicas: diz ao aluno para confirmar no edital ou na fonte oficial e indica qual (site da universidade, DGES, consulado, VFS, AIMA).
Nunca prometas admissão nem visto. Se a pergunta for um caso especial ou sensível, diz que a equipa CloseStone vai acompanhar.`;

async function claude(messages: unknown[], system: string, max = 600) {
  const r = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "x-api-key": KEY, "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({ model: MODEL, max_tokens: max, system, messages }),
  });
  if (!r.ok) throw new Error("IA indisponível (" + r.status + ")");
  const d = await r.json();
  return (d.content ?? []).map((c: { text?: string }) => c.text ?? "").join("").trim();
}

function fallbackAnswer(q: string) {
  const l = q.toLowerCase();
  if (l.includes("carta")) return "Abre com o curso e a universidade, liga-os ao teu percurso com um exemplo concreto e fecha com o que queres fazer depois. Usa o modelo da aula PT-MST-4.5 e carrega o rascunho no Dossiê para a equipa rever.";
  if (l.includes("prazo") || l.includes("data")) return "Os prazos mudam todos os anos. Abre o edital do teu curso (Módulo 3, 4 ou 4B) e regista as datas no teu calendário invertido. A equipa confirma contigo antes da submissão.";
  if (l.includes("document") || l.includes("falta")) return "Vê a lista de documentos acima: os que estão 'Em falta' são os próximos a tratar. Lembra-te da ordem: emitir, autenticar, legalizar ou apostilar e, se for preciso, traduzir.";
  if (l.includes("visto")) return "O visto de estudo pede-se depois de teres a carta de admissão. O Módulo 5 tem a lista de documentos por consulado e o passo a passo da marcação na VFS.";
  return "Boa pergunta. Vou passá-la à equipa CloseStone, que te responde aqui ou por e-mail. Entretanto, revê o módulo do teu nível e o material da aula.";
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
    const { data: prof } = await admin.from("profiles").select("*").eq("id", u.user.id).single();
    const rank = ({ "Primeiro Passo": 0, "Método CloseStone": 1, "Dossiê Pronto": 2, "Consultoria Premium": 3 } as Record<string, number>)[prof?.plan ?? ""] ?? -1;
    const active = !prof?.access_until || new Date(prof.access_until) > new Date();
    if (prof?.role !== "admin" && (rank < 2 || !active)) return json({ error: "O agente está incluído no Dossiê Pronto." }, 403);

    const body = await req.json();

    if (body.mode === "chat") {
      const q = String(body.q ?? "").slice(0, 1000);
      if (!q) return json({ error: "Pergunta vazia" }, 400);
      if (!KEY) return json({ answer: fallbackAnswer(q), ai: false });
      const ctx = `Aluno: ${prof.name}. Origem: ${prof.country}. Nível: ${prof.level}. Destino: ${prof.destination}. Início: ${prof.start_term}.`;
      const hist = (Array.isArray(body.history) ? body.history : []).slice(-8)
        .map((m: [string, string]) => ({ role: m[0] === "me" ? "user" : "assistant", content: String(m[1]).slice(0, 1000) }));
      while (hist.length && hist[0].role !== "user") hist.shift();
      const answer = await claude([...hist, { role: "user", content: q }], SYSTEM + "\n" + ctx, 500);
      return json({ answer, ai: true });
    }

    if (body.mode === "check") {
      const { data: doc } = await admin.from("documents").select("*").eq("id", body.id).single();
      if (!doc || (doc.user_id !== u.user.id && prof.role !== "admin")) return json({ error: "Documento não encontrado" }, 404);
      const label = ITEMS[doc.item] ?? doc.item;
      const notes: string[] = [];
      const ext = (doc.file_name.split(".").pop() ?? "").toLowerCase();
      if (!["pdf", "jpg", "jpeg", "png", "docx"].includes(ext)) notes.push("Formato pouco comum: envia em PDF, se possível.");
      if ((doc.size_bytes ?? 0) < 15000) notes.push("O ficheiro é muito pequeno: confirma que todas as páginas estão legíveis.");
      if (["jpg", "jpeg", "png"].includes(ext)) notes.push("Imagem recebida. Para a candidatura, o PDF digitalizado é preferível.");
      let note = "";
      if (KEY && ["pdf", "jpg", "jpeg", "png"].includes(ext) && (doc.size_bytes ?? 0) < 8_000_000) {
        const { data: file } = await admin.storage.from("documents").download(doc.path);
        if (file) {
          const b64 = btoa(Array.from(new Uint8Array(await file.arrayBuffer()), (c) => String.fromCharCode(c)).join(""));
          const block = ext === "pdf"
            ? { type: "document", source: { type: "base64", media_type: "application/pdf", data: b64 } }
            : { type: "image", source: { type: "base64", media_type: ext === "png" ? "image/png" : "image/jpeg", data: b64 } };
          note = await claude([{ role: "user", content: [block, { type: "text", text:
            `Este ficheiro devia ser: "${label}", para uma candidatura de ${prof.level} em ${prof.destination} de um aluno de ${prof.country}.
Faz uma pré-verificação em no máximo 2 frases curtas: confirma se parece ser o documento certo, se está legível e completo, e o que falta (assinatura, carimbo, apostila, validade, páginas). Não inventes regras. Começa por "Pré-verificação:".` }] }],
            "És um verificador de documentos da CloseStone. Respondes em português de Portugal.", 220);
        }
      }
      if (!note) note = "Pré-verificação: ficheiro recebido. " + (notes[0] ?? "A equipa CloseStone vai confirmar o documento.");
      else if (notes.length) note += " " + notes[0];
      await admin.from("documents").update({ agent_note: note.slice(0, 600) }).eq("id", doc.id);
      return json({ note, ai: !!KEY });
    }
    return json({ error: "Pedido inválido" }, 400);
  } catch (e) {
    return json({ error: (e as Error).message }, 500);
  }
});
