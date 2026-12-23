// Yazıpark iletişim formu: gelen mesajı e-posta olarak iletir.
// Alıcı adresi kodda durmaz: Cloudflare'de ALICI adlı gizli değişkendedir.
const GONDEREN = { email: "form@hesapes.com", name: "Yazıpark web formu" };
const IZINLI = ["https://yazipark.com", "https://www.yazipark.com", "https://yazipark.hesapes.com"];

const temiz = (v, n) => (typeof v === "string" ? v.trim().slice(0, n) : "");
const yanit = (durum, govde) => Response.json(govde, { status: durum });

export default {
  // Site ileride başka bir sunucuda durursa form yine çalışsın diye CORS başlıkları eklenir.
  async fetch(req, env) {
    const kaynak = req.headers.get("Origin");
    const r = req.method === "OPTIONS" ? new Response(null, { status: 204 }) : await isle(req, env);
    r.headers.set("Vary", "Origin");
    if (IZINLI.includes(kaynak)) {
      r.headers.set("Access-Control-Allow-Origin", kaynak);
      r.headers.set("Access-Control-Allow-Methods", "POST");
      r.headers.set("Access-Control-Allow-Headers", "Content-Type");
    }
    return r;
  },
};

async function isle(req, env) {
  if (new URL(req.url).pathname !== "/api/iletisim") return yanit(404, { hata: "bulunamadi" });
  if (req.method !== "POST") return yanit(405, { hata: "yontem" });
  if (!IZINLI.includes(req.headers.get("Origin"))) return yanit(403, { hata: "kaynak" });

  let d;
  try { d = await req.json(); } catch { return yanit(400, { hata: "govde" }); }
  if (!d || typeof d !== "object") return yanit(400, { hata: "govde" });
  if (temiz(d.website, 10)) return yanit(200, { tamam: true }); // bot tuzağı

  const konu = temiz(d.konu, 150).replace(/[\r\n]+/g, " ");
  const aciklama = temiz(d.aciklama, 5000);
  const eposta = temiz(d.eposta, 200);
  if (!konu || !aciklama) return yanit(400, { hata: "eksik" });
  if (eposta && !/^[^\s@<>,;]+@[^\s@<>,;]+\.[^\s@<>,;]+$/.test(eposta)) return yanit(400, { hata: "eposta" });

  const ileti = {
    to: env.ALICI,
    from: GONDEREN,
    subject: "Web formu: " + konu,
    text: `Konu: ${konu}\nE-posta: ${eposta || "yazılmadı"}\n\n${aciklama}\n`,
  };
  if (eposta) ileti.replyTo = eposta;
  if (!env.ALICI) { console.error("ALICI tanımlı değil"); return yanit(502, { hata: "ayar" }); }
  try { await env.EMAIL.send(ileti); }
  catch (e) { console.error("gonderim", e.code, e.message); return yanit(502, { hata: "gonderim", kod: e.code || e.name }); }
  return yanit(200, { tamam: true });
}
