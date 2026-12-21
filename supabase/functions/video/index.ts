// Vídeos CloseStone no Bunny Stream.
// create: o admin cria o vídeo e recebe a assinatura para enviar o ficheiro direto ao Bunny (TUS).
// play: o aluno com acesso ao módulo recebe um link de reprodução assinado, válido por 4 horas.
// status / delete: só admin.
import "jsr:@supabase/functions-js/edge-runtime.d.ts";
import { createClient } from "npm:@supabase/supabase-js@2";

const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, x-client-info, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};
const json = (b: unknown, s = 200) =>
  new Response(JSON.stringify(b), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });

const LIB = Deno.env.get("BUNNY_LIBRARY_ID") ?? "";
const KEY = Deno.env.get("BUNNY_API_KEY") ?? "";
const TOKEN = Deno.env.get("BUNNY_TOKEN_KEY") ?? "";
const API = `https://video.bunnycdn.com/library/${LIB}`;

async function sha256hex(s: string) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return Array.from(new Uint8Array(d), (b) => b.toString(16).padStart(2, "0")).join("");
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response("ok", { headers: CORS });
  try {
    const url = Deno.env.get("SUPABASE_URL")!;
    const auth = req.headers.get("Authorization") ?? "";
    const user = createClient(url, Deno.env.get("SUPABASE_ANON_KEY")!, { global: { headers: { Authorization: auth } } });
    const admin = createClient(url, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
    const { data: u } = await user.auth.getUser();
    if (!u?.user) return json({ error: "Inicia sessão" }, 401);
    const body = await req.json().catch(() => ({}));
    const { data: isAdmin } = await user.rpc("is_admin");

    if (body.mode === "config") return json({ bunny: !!(LIB && KEY), protected: !!TOKEN });
    if (!LIB || !KEY) return json({ error: "O Bunny Stream ainda não está ligado." }, 400);

    if (body.mode === "create") {
      if (!isAdmin) return json({ error: "Sem permissão" }, 403);
      const code = String(body.code ?? "");
      const { data: les } = await admin.from("lessons").select("code,title,module_id,video_path").eq("code", code).single();
      if (!les) return json({ error: "Aula não encontrada" }, 404);
      const r = await fetch(`${API}/videos`, {
        method: "POST",
        headers: { AccessKey: KEY, "Content-Type": "application/json", accept: "application/json" },
        body: JSON.stringify({ title: `${les.code} · ${les.title}` }),
      });
      if (!r.ok) return json({ error: "O Bunny recusou criar o vídeo (" + r.status + ")" }, 502);
      const v = await r.json();
      const expire = Math.floor(Date.now() / 1000) + 6 * 3600;
      const signature = await sha256hex(LIB + KEY + expire + v.guid);
      return json({ guid: v.guid, library: LIB, expire, signature });
    }

    if (body.mode === "attach") {
      if (!isAdmin) return json({ error: "Sem permissão" }, 403);
      const { data: les } = await admin.from("lessons").select("video_path").eq("code", body.code).single();
      const old = les?.video_path;
      await admin.from("lessons").update({ video_path: "bunny:" + body.guid, updated_at: new Date().toISOString() }).eq("code", body.code);
      if (old?.startsWith("bunny:") && old.slice(6) !== body.guid) {
        await fetch(`${API}/videos/${old.slice(6)}`, { method: "DELETE", headers: { AccessKey: KEY } });
      } else if (old && !old.startsWith("bunny:")) {
        await admin.storage.from("videos").remove([old]);
      }
      return json({ ok: true });
    }

    if (body.mode === "status") {
      if (!isAdmin) return json({ error: "Sem permissão" }, 403);
      const ids: string[] = (body.ids ?? []).slice(0, 100);
      const out: Record<string, unknown> = {};
      await Promise.all(ids.map(async (id) => {
        const r = await fetch(`${API}/videos/${id}`, { headers: { AccessKey: KEY, accept: "application/json" } });
        if (r.ok) { const v = await r.json(); out[id] = { status: v.status, progress: v.encodeProgress, length: v.length }; }
      }));
      return json(out);
    }

    if (body.mode === "delete") {
      if (!isAdmin) return json({ error: "Sem permissão" }, 403);
      await fetch(`${API}/videos/${body.guid}`, { method: "DELETE", headers: { AccessKey: KEY } });
      return json({ ok: true });
    }

    if (body.mode === "play") {
      const { data: les } = await admin.from("lessons").select("module_id,video_path,published").eq("code", body.code).single();
      if (!les?.video_path?.startsWith("bunny:")) return json({ error: "Vídeo não encontrado" }, 404);
      const { data: ok } = await user.rpc("module_access", { mid: les.module_id });
      if (!ok || (!les.published && !isAdmin)) return json({ error: "Esta aula não está incluída no teu plano." }, 403);
      const id = les.video_path.slice(6);
      const expires = Math.floor(Date.now() / 1000) + 4 * 3600;
      let src = `https://iframe.mediadelivery.net/embed/${LIB}/${id}?autoplay=false&preload=true&responsive=true`;
      if (TOKEN) src += `&token=${await sha256hex(TOKEN + id + expires)}&expires=${expires}`;
      return json({ src });
    }

    return json({ error: "Pedido inválido" }, 400);
  } catch (e) {
    return json({ error: (e as Error).message }, 500);
  }
});
