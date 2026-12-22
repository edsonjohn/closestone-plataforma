// Divide app/index.html em ficheiros pequenos e comprimidos para publicar (dist/)
const fs = require('fs'), path = require('path');
const { minify } = require('/tmp/sbjs/node_modules/terser');
const csso = require('/tmp/sbjs/node_modules/csso');
const ROOT = path.resolve(__dirname, '..');
let h = fs.readFileSync(path.join(ROOT, 'app/index.html'), 'utf8');
const OUT = path.join(ROOT, 'dist'); fs.rmSync(OUT, { recursive: true, force: true }); fs.mkdirSync(OUT);
const LIMIT = 46000;

(async () => {
  // CSS
  let css = '';
  // só blocos <style> fora de <script> (há HTML com <style> dentro de strings JS)
  h = h.split(/(<script[\s\S]*?<\/script>)/).map(seg => seg.startsWith('<script') ? seg : seg.replace(/<style>([\s\S]*?)<\/style>/g, (_, c) => { css += c + '\n'; return ''; })).join('');
  css = csso.minify(css, { restructure: false }).css;
  const cssParts = [];
  { let cur = ''; for (const rule of css.split(/(?<=\})/)) { if ((cur + rule).length > LIMIT) { cssParts.push(cur); cur = ''; } cur += rule; } if (cur) cssParts.push(cur); }
  cssParts.forEach((c, i) => fs.writeFileSync(path.join(OUT, `s${i}.css`), c));
  h = h.replace('</head>', cssParts.map((_, i) => `<link rel="stylesheet" href="s${i}.css">`).join('') + '</head>');

  // Biblioteca Supabase via CDN com SRI
  h = h.replace('<script src="/supabase.js"></script>', '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.49.1/dist/umd/supabase.js" integrity="sha384-tuevtT+97g9yLeuT/m52ejUJbc0hzsN6MPLiQEccySreiGjrcgk2tMBJR7/l6HGM" crossorigin="anonymous"></script>');

  // Script principal: tirar o bloco exterior e dividir em pontos seguros
  const a = h.indexOf('<script>\n{\n'), b = h.indexOf('\n}\n</script>', a);
  const body = h.slice(a + '<script>\n{\n'.length, b);
  const lines = body.split('\n');
  // pontos de corte: linha que começa uma declaração de topo e cujo prefixo compila
  const vm = require('vm');
  const ok = s => { try { new vm.Script(s); return true; } catch { return false; } };
  const chunks = []; let start = 0;
  while (start < lines.length) {
    let best = -1;
    for (let end = start + 1; end <= lines.length; end++) {
      const src = lines.slice(start, end).join('\n');
      if (src.length > LIMIT * 0.9 && best > 0) break;
      if (end === lines.length || /^(function |async function |const |let |document\.|\$\(|addEventListener|\/\*)/.test(lines[end])) {
        if (ok(src)) best = end;
      }
    }
    if (best < 0) throw new Error('sem ponto de corte em ' + start);
    chunks.push(lines.slice(start, best).join('\n')); start = best;
  }
  const out = [];
  for (const c of chunks) {
    const m = (await minify(c, { compress: { passes: 1 }, mangle: false, format: { comments: false } })).code;
    if (m.length > LIMIT) {
      // dividir outra vez ao meio
      throw new Error('bloco grande demais: ' + m.length);
    }
    out.push(m);
  }
  // juntar blocos pequenos
  const merged = []; let cur = '';
  for (const m of out) { if (cur && (cur + '\n' + m).length > LIMIT) { merged.push(cur); cur = ''; } cur += (cur ? '\n' : '') + m; }
  if (cur) merged.push(cur);
  merged.forEach((m, i) => fs.writeFileSync(path.join(OUT, `a${i}.js`), m));
  h = h.slice(0, a) + merged.map((_, i) => `<script src="a${i}.js"></script>`).join('\n') + h.slice(b + '\n}\n</script>'.length);
  h = h.replace('<head>', '<head>\n<meta name="robots" content="noindex,nofollow">');
  h = h.replace(/\n\s+/g, '\n');
  fs.writeFileSync(path.join(OUT, 'index.html'), h);
  fs.copyFileSync(path.join(ROOT, 'app/vercel.json'), path.join(OUT, 'vercel.json'));
  for (const f of fs.readdirSync(OUT)) console.log(f, fs.statSync(path.join(OUT, f)).size);
})().catch(e => { console.error(e); process.exit(1); });
