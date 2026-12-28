# Yazıpark sitesi

Cloudflare Workers üzerinde çalışan tek sayfalık site ve iletişim formu.
`main` dalına yapılan her push, Cloudflare üzerinden kendiliğinden yayına alınır.

- `public/index.html`: site
- `public/en/index.html`: sitenin İngilizcesi. Elle düzenlenmez; `public/index.html` değişince çeviriler `araclar/en-uret.py` içinde güncellenir ve `python3 araclar/en-uret.py` çalıştırılır.
- `src/worker.js`: formu e-posta olarak ileten servis (`/api/iletisim`)
- `wrangler.toml`: alan adı ve yayın ayarları
- `ALICI`: form mesajlarının gideceği adres. Kodda durmaz, Cloudflare'de Worker > Settings > Variables and Secrets altında gizli değişken olarak tanımlanır.

## yazipark.com'a geçiş

1. yazipark.com alan adını Cloudflare'e ekleyin (alan adı firmasında ad sunucularını değiştirerek). Mevcut MX kayıtlarını da taşıyın.
2. `wrangler.toml` içindeki iki yazipark.com satırının başındaki `#` işaretini kaldırın.
3. İsterseniz `public/index.html` içindeki bilgi@hesapes.com adresini değiştirin.
4. `public/index.html` içindeki `hreflang` adreslerini yeni alan adıyla değiştirip `python3 araclar/en-uret.py` çalıştırın.
5. Değişikliği `main` dalına gönderin.
