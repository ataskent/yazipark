#!/usr/bin/env python3
"""public/index.html dosyasından İngilizce sayfayı (public/en/index.html) üretir.

Kullanım: python3 araclar/en-uret.py
Türkçe sayfada bir metin değişirse aşağıdaki sözlük de güncellenmelidir;
çevirisi olmayan ya da artık kullanılmayan metin kalırsa betik hata verir, dosya yazmaz.
"""
import html, pathlib, re, sys

KOK = pathlib.Path(__file__).resolve().parent.parent / "public"
ADRES = "Ünalan Mah. Sarnıç Sk. New City İstanbul A1 Blok No: 3/A1 İç Kapı No: 10, 34700 Üsküdar/İstanbul"

# Çevrilmeden kalan metinler: adlar, unvan, kod parçaları
AYNI = {
    "YAZIPARK", "Yazıpark", "RAX Framework", "Reflex Asistan", "Yazıpark Bilgi Sistemleri",
    "Yazıpark Bilgi Sistemleri Limited Şirketi", "YAZIPARK BİLGİ SİSTEMLERİ LİMİTED ŞİRKETİ",
    "(YAZIPARK BILGI SISTEMLERI LIMITED SIRKETI)", "bilgi@hesapes.com", "CRM", "·",
    ".NET", "PostgreSQL", "Blazor", ".NET MAUI", "REST API", "API", "SQL", "AI", "Model", "λ", "f(x)", "0x1F",
}

METIN = {
    # Menü
    "Yapay Zeka": "AI", "Ürünler": "Products", "Hizmetler": "Services", "Nasıl Çalışırız": "How We Work",
    "Hakkımızda": "About Us", "İletişim": "Contact", "EN": "TR",
    # Giriş slaytı
    "Yazılımı": "We put software at the heart of your business with", "yapay zeka": "AI",
    "ile işinizin merkezine taşıyoruz": "",
    "Yazıpark Bilgi Sistemleri, 2014'ten bu yana işletmelere özel yazılım geliştiriyor, kurumsal sistemleri birbirine bağlıyor ve yapay zekayı günlük işin içine yerleştiriyor.":
        "Since 2014, Yazıpark Bilgi Sistemleri has been developing custom software for businesses, connecting enterprise systems and making AI part of everyday work.",
    "Fatura, irsaliye ve siparişi": "Invoices, delivery notes and orders,", "kendi okuyan": "read automatically",
    "sistemler kuruyoruz": "by the systems we build",
    "Gelen belgeyi yapay zeka okur, bilgileri ERP'nize aktarır. Kritik işlemler sizin onayınızla yapılır, her adım kayıt altında kalır.":
        "AI reads the incoming document and transfers the data to your ERP. Critical actions need your approval, and every step is logged.",
    "Ayrı çalışan sistemlerinizi": "We bring your separate systems together in", "tek akışta": "one flow", "buluşturuyoruz": "",
    "Kullandığınız programları birbirine bağlıyoruz. Bilgi bir yere girilince diğerlerine de ulaşır, aynı işi iki kez yapmazsınız.":
        "We connect the programs you already use. Enter information once and it reaches the others, so you never do the same work twice.",
    "Projenizi sıfırdan değil,": "We build your project not from scratch, but on", "sağlam bir altyapı": "a solid foundation",
    "üzerine kuruyoruz": "",
    "Uygulamanızı, birikimimizle geliştirdiğimiz RAX Framework üzerinde kuruyoruz. Temel hazır olduğu için doğrudan sizin işinize odaklanır, canlıya aldıktan sonra da yanınızda oluruz.":
        "We build your application on RAX Framework, which we developed from our own experience. With the groundwork in place, we focus directly on your business and stay with you after go-live.",
    "Projenizi konuşalım": "Let's talk about your project", "Hizmetlerimiz": "Our services",
    "2014'ten beri": "Since 2014", "PMP sertifikalı proje yönetimi": "PMP-certified project management",
    "Son teknoloji": "Latest technology", "Modern mimari": "Modern architecture",
    "Yazılım Geliştirme": "Software Development", "RAX Framework AI ile": "RAX Framework with AI",
    "Hızlı ve Stabil Ürünler": "Fast and Stable Products", "PMP sertifikalı": "PMP-certified", "Proje Yönetimi": "Project Management",
    # Yapay zeka
    "Yapay zeka": "Artificial intelligence", "Sohbet eden değil, iş bitiren yapay zeka": "AI that gets work done, not just chats",
    "Yapay zekayı işletmenizin kurallarıyla çalıştırıyoruz: neyi yapabileceği belli, her adımı kayıtlı, kritik işlemler sizin onayınızla.":
        "We run AI by your company's rules: what it may do is defined, every step is logged, and critical actions need your approval.",
    "Müşteriye anında cevap": "Instant answers for customers",
    "Sık sorulan sorular, fiyat ve saat bilgisi, randevu alma.": "Frequently asked questions, prices and opening hours, appointment booking.",
    "Belgeden sisteme": "From document to system",
    "Fatura, irsaliye ve sipariş belgelerini okuyup ERP'ye aktarma.": "Reading invoices, delivery notes and orders and transferring them to your ERP.",
    "Ölçülebilir sonuç": "Measurable results", "Tamamlanan iş sayısı, süre ve maliyet raporları.": "Reports on completed tasks, time and cost.",
    # Ürünler
    "Ürünlerimiz": "Our products", "Kendi geliştirdiğimiz ürünler": "Products we develop ourselves",
    "Uygulamalarımızı RAX Framework üzerinde geliştiriyoruz; işinizi sıfırdan değil, sağlam bir altyapı üzerine kuruyoruz.":
        "We develop our applications on RAX Framework, so your project starts from a solid foundation rather than from scratch.",
    "Ekranlar": "Screens", "AI araçları": "AI tools", "Uygulama altyapısı": "Application framework",
    "Model odaklı uygulama çatısı: veri modelini yazdığınızda ekranlar, API'ler, SQL ve yapay zeka araç tanımları kendiliğinden oluşur. .NET ve PostgreSQL üzerinde, çok kiracılı kurumsal uygulamalar için.":
        "A model-driven application framework: write the data model, and the screens, APIs, SQL and AI tool definitions are generated for you. Built on .NET and PostgreSQL for multi-tenant enterprise applications.",
    "Mikro eğitim": "Microlearning", "Reflex Mikro Eğitim": "Reflex Microlearning",
    "Çalışanlara kısa eğitimler sunan mikro eğitim platformu. RAX üzerinde geliştirildi.": "A microlearning platform that delivers short training sessions to employees. Built on RAX.",
    "Hazırlayan": "Preparer", "Onaylayan": "Approver", "E-imza": "E-sign", "Onay akışı": "Approval workflow", "İmzadar": "İmzadar",
    "Belgeler için e-imzalı onay rotaları: kim, hangi sırayla, ne zaman onayladı. ERP sistemleriyle entegre çalışır.":
        "E-signed approval routes for documents: who approved, in what order and when. Integrates with ERP systems.",
    "Yapay zeka modelleri": "AI models", "Bulut ve kendi sunucunuz": "Cloud or your own server",
    # Hizmetler
    "Analizden canlıya, işin tamamı": "The whole job, from analysis to go-live",
    "İhtiyacı birlikte çıkarır, yazılımı geliştirir, mevcut sistemlerinize bağlar ve canlıya aldıktan sonra da yanınızda oluruz.":
        "We work out the requirements with you, develop the software, connect it to your existing systems and stay with you after go-live.",
    "Yapay zeka çalışmaları": "AI solutions",
    "Yapay zekayı işletmenin gerçek işlerine bağlayan, sınırları ve kayıtları belli çözümler.": "Solutions that connect AI to the real work of the business, with clear limits and records.",
    "Müşteri hizmetleri ve randevu asistanları": "Customer service and appointment assistants",
    "Belgeden veri okuyup ERP'ye aktarma": "Reading data from documents into your ERP", "Kurum içi yapay zeka asistanları": "In-house AI assistants",
    "Özel yazılımlar": "Custom software",
    "Hazır paketlerin karşılamadığı süreçler için web, masaüstü ve mobil uygulamalar.": "Web, desktop and mobile applications for processes that off-the-shelf packages don't cover.",
    "Depo el terminali uygulamaları": "Warehouse handheld terminal applications", "Üretim takip ekranları": "Production tracking screens",
    "ERP entegrasyonları ve REST API'ler": "ERP integrations and REST APIs", "PDKS": "Time and attendance (PDKS)",
    "Personel devam kontrol, vardiya ve puantaj çözümleri.": "Solutions for employee attendance, shifts and timesheets.",
    "Giriş-çıkış kayıtlarının raporlanması": "Reporting of clock-in and clock-out records", "Vardiya ve puantaj hesapları": "Shift and timesheet calculations",
    "İnsan kaynakları sistemlerine aktarım": "Transfer to HR systems",
    "Müşteri, teklif, görüşme ve satış fırsatlarını tek yerde toplayan çözümler.": "Solutions that bring customers, quotes, conversations and sales opportunities together in one place.",
    "Teklif ve satış takibi": "Quote and sales tracking", "Görüşme ve arama kayıtları": "Meeting and call records", "Mevcut sistemlerle entegrasyon": "Integration with existing systems",
    "Proje yönetimi": "Project management",
    "PMP sertifikalı proje yönetimi danışmanlığı ve proje takip yazılımları.": "PMP-certified project management consulting and project tracking software.",
    "Kapsam, plan ve risk yönetimi": "Scope, schedule and risk management", "Görev, kaynak ve zaman takibi": "Task, resource and time tracking",
    "ERP seçimi ve geçiş projeleri": "ERP selection and migration projects", "Veritabanı ve danışmanlık": "Database and consulting",
    "Kurumsal verinin hızlı, güvenli ve doğru çalışması için mimari ve performans desteği.": "Architecture and performance support to keep enterprise data fast, secure and accurate.",
    "PostgreSQL performans iyileştirme": "PostgreSQL performance tuning", "SQL Server'dan PostgreSQL'e geçiş": "Migration from SQL Server to PostgreSQL",
    "Çok kiracılı mimari tasarımı": "Multi-tenant architecture design",
    # Süreç
    "Nasıl çalışırız": "How we work", "Küçük başlar, çalışan sonuçla ilerleriz": "We start small and move forward with working results",
    "Dinleme": "Listening", "Sürecinizi ve sizi en çok yoran işi birlikte çıkarırız.": "Together we map your process and the work that costs you the most effort.",
    "İlk sürüm": "First version", "Kısa sürede gerçek veriyle çalışan ilk sürümü teslim ederiz.": "We quickly deliver a first version that works with real data.",
    "Büyütme": "Growth", "Kullanıma göre geliştirir, mevcut sistemlerinize bağlarız.": "We improve it based on actual use and connect it to your existing systems.",
    "Destek": "Support", "Canlıya geçişten sonra bakım ve destek veririz.": "We provide maintenance and support after go-live.",
    # Hakkımızda
    "Yazıpark Bilgi Sistemleri Limited Şirketi, 2014'ten bu yana işletmelere özel yazılım geliştiren, İstanbul merkezli bir yazılım ve danışmanlık şirketidir.":
        "Yazıpark Bilgi Sistemleri Limited Şirketi is an Istanbul-based software and consulting company that has been developing custom software for businesses since 2014.",
    "Özel yazılımlar, ERP entegrasyonları, PDKS ve CRM çözümleri geliştiriyor, PMP sertifikalı proje yönetimi danışmanlığı veriyoruz. Uygulamalarımızı kendi altyapımız olan RAX Framework üzerinde kuruyoruz; Reflex Mikro Eğitim ve İmzadar da kendi ürünlerimiz arasında.":
        "We develop custom software, ERP integrations, and time-and-attendance and CRM solutions, and provide PMP-certified project management consulting. We build our applications on our own RAX Framework; Reflex Microlearning and İmzadar are also among our own products.",
    "Yapay zekayı işletmelerin günlük işine, sınırları belli ve kayıt altında çalışacak biçimde yerleştiriyoruz. İşletmelerin WhatsApp mesajlarını yanıtlayacak":
        "We make AI part of a business's everyday work, with clear limits and full records. In this area we are also developing",
    "da bu alanda geliştirdiğimiz ürün.": ", which will answer businesses' WhatsApp messages.",
    "Ticari unvan": "Legal name", "Faaliyet alanı": "Business activity", "Yazılım geliştirme ve danışmanlık": "Software development and consulting",
    "Adres": "Address", ADRES: ADRES + ", Türkiye", "0532 173 31 70": "+90 532 173 31 70",
    # İletişim
    "Aklınızdaki işi kısaca anlatın; size uygun yolu ve ilk adımı birlikte belirleyelim.": "Tell us briefly what you have in mind, and we'll work out the right approach and the first step together.",
    "Hemen arayın": "Call now", "Konu": "Subject", "E-posta": "Email", "(isteğe bağlı)": "(optional)", "Açıklama": "Message", "Gönder": "Send", "Telefon": "Phone",
    "© 2026 Tüm hakları saklıdır.": "© 2026 All rights reserved.",
}

OZNITELIK = {
    "Yazıpark ana sayfa": "Yazıpark home page", "Menüyü aç": "Open menu", "slayt gösterisi": "carousel", "Tanıtım": "Introduction",
    "1. tanıtım yazısı": "Slide 1", "2. tanıtım yazısı": "Slide 2", "3. tanıtım yazısı": "Slide 3", "4. tanıtım yazısı": "Slide 4",
    "Slaytı durdur": "Pause slides", "Aşağı kaydır": "Scroll down", "Örneğin: Depo uygulaması": "For example: Warehouse application",
    "Dönüş için adresiniz": "Your address for our reply", "İhtiyacınızı kısaca anlatın": "Briefly describe what you need",
    "Sayfanın başına dön": "Back to top", "English": "Türkçe",
}

# Etiket, başlık ve betik içindeki tam parçalar
PARCA = [
    ('<html lang="tr">', '<html lang="en">'),
    ("<title>Yazıpark Bilgi Sistemleri | Yazılım Geliştirme ve Danışmanlık</title>", "<title>Yazıpark Bilgi Sistemleri | Software Development and Consulting</title>"),
    ('content="Yazıpark Bilgi Sistemleri Ltd. Şti.: yapay zeka çözümleri, RAX Framework, Reflex Mikro Eğitim, PDKS, proje yönetimi, CRM ve özel yazılım geliştirme."',
     'content="Yazıpark Bilgi Sistemleri Limited Şirketi: AI solutions, RAX Framework, Reflex Microlearning, time and attendance, project management, CRM and custom software development."'),
    ('href="/en/" hreflang="en" lang="en"', 'href="/" hreflang="tr" lang="tr"'),
    ('<a href="/reflex-asistan/">', '<a href="/reflex-asistan/#en">'),
    ("'Mesajınız gönderilemedi. Lütfen bilgi@hesapes.com adresine yazın ya da 0532 173 31 70 numarasını arayın.'",
     "'Your message could not be sent. Please email bilgi@hesapes.com or call +90 532 173 31 70.'"),
    ("'Lütfen konu ve açıklamayı doldurun; e-posta yazdıysanız geçerli olmalı.'", "'Please fill in the subject and message; if you enter an email address, it must be valid.'"),
    ("'Gönderiliyor…'", "'Sending…'"), ("'Mesajınız bize ulaştı, teşekkür ederiz.'", "'We have received your message, thank you.'"),
    ("durdu?'Slaytı oynat':'Slaytı durdur'", "durdu?'Play slides':'Pause slides'"),
]

hatalar, kullanilan = [], set()

def metin(m):
    ham = m.group(0)
    t = html.unescape(ham.strip())
    if not t or t in AYNI or (t not in METIN and not re.search(r"[^\W\d_]", t)):
        return ham
    if t not in METIN:
        hatalar.append("çevirisi yok: " + t); return ham
    kullanilan.add(t)
    en = METIN[t]
    if not en:
        return ""
    bas = "" if en.startswith(",") else ham[: len(ham) - len(ham.lstrip())]
    return bas + html.escape(en, quote=False) + ham[len(ham.rstrip()):]

def etiket(m):
    def oz(a):
        v = a.group(2)
        if v in AYNI: return a.group(0)
        if v not in OZNITELIK:
            hatalar.append("öznitelik çevirisi yok: " + v); return a.group(0)
        kullanilan.add(("oz", v)); return a.group(1) + OZNITELIK[v] + '"'
    return re.sub(r'(\b(?:aria-label|aria-roledescription|placeholder|title|alt)=")([^"]*)"', oz, m)

s = (KOK / "index.html").read_text(encoding="utf-8")
for a, b in PARCA:
    if s.count(a) != 1: hatalar.append(f"{s.count(a)} kez geçiyor, 1 olmalı: {a}")
    s = s.replace(a, b)
i = s.index("<body")
cikti = []
for p in re.split(r"(<script.*?</script>|<style.*?</style>|<!--.*?-->|<[^>]+>)", s[i:], flags=re.S):
    if p.startswith(("<script", "<style", "<!--")): cikti.append(p)
    elif p.startswith("<"): cikti.append(etiket(p))
    else: cikti.append(re.sub(r".+", metin, p, count=1, flags=re.S))
hatalar += ["kullanılmayan çeviri: " + k for k in METIN if k not in kullanilan]
hatalar += ["kullanılmayan öznitelik çevirisi: " + k for k in OZNITELIK if ("oz", k) not in kullanilan]
if hatalar:
    sys.exit("\n".join(dict.fromkeys(hatalar)))
(KOK / "en").mkdir(exist_ok=True)
(KOK / "en" / "index.html").write_text(s[:i] + "".join(cikti), encoding="utf-8")
print("yazıldı: public/en/index.html")
