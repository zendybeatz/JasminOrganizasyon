from pathlib import Path
import html, json, re
from urllib.parse import quote, urlparse

ROOT=Path(__file__).parent
OUT=ROOT
ASSETS=OUT/'assets'
# Alan adı bağlanınca yalnızca bu satırı değiştirin (ör. 'https://www.alanadi.com') ve `python build.py` çalıştırın.
BASE='https://zendybeatz.github.io/JasminOrganizasyon'
PREFIX=urlparse(BASE).path.rstrip('/')
PHONE='0534 609 22 79'
WA='https://wa.me/905346092279'
def rebase(doc):
    """Kök bağlantıları alt klasörde yayına uygun hale getirir."""
    doc=re.sub(r'((?:href|src|data-photo)=")/(?!/)',lambda m:m[1]+PREFIX+'/',doc)
    return re.sub(r'srcset="[^"]*"',lambda m:m[0].replace('/assets/',PREFIX+'/assets/'),doc)
def esc(x): return html.escape(str(x),quote=True)
def whatsapp(topic='organizasyon'): return WA+'?text='+quote('Merhaba Jasmin Organizasyon, '+topic+' hakkında bilgi ve teklif almak istiyorum.')

services=[
('kina-organizasyonu','Kına organizasyonu','Kına gecenize yaraşan bir atmosfer.','Kırmızı, mürdüm, zümrüt veya lacivert renklerde kına fonları, taht seçenekleri ve dekoratif ışıklarla gecenize özel bir kurulum planlayalım.','kina-kirmizi.webp','red',['Kına tahtı ve oturma grubu','Perde ve çiçek fonu','Dekoratif aydınlatma','Konsepte uygun renk seçimi'],'Mekânın ölçüsü ve kına akışınız, tahtın yerleşimini belirler. Açık havada rüzgâr ve zemin koşullarını; kapalı alanda geçiş yollarını ve sahne ölçüsünü birlikte değerlendirelim.'),
('soz-nisan-organizasyonu','Söz ve nişan organizasyonu','Birlikte başlayan hikâyenize özel.','Evde, bahçede veya davet alanında söz ve nişan töreni için oturma grubu, fon, çiçek ve ışık detaylarıyla şık bir konsept oluşturalım.','nisan-krem.webp','cream',['Söz ve nişan fonu','Oturma grubu','Çiçek detayları','Mekâna uygun kurulum'],'Aile arasında evde yapılan bir söz merasimi ile geniş bir davet alanındaki nişan aynı kurulum gereksinimlerine sahip değildir. Fotoğraf alanı, misafir geçişi ve masa yerleşimini rezervasyon öncesinde netleştirelim.'),
('evlilik-teklifi','Evlilik teklifi organizasyonu','Hayatınızın en güzel evetine.','Işıklı MARRY ME harfleri, kalp dekoru, kırmızı halı ve romantik ışık detaylarıyla unutulmaz bir teklif sahnesi tasarlayalım.','evlilik-teklifi.webp','wine',['Işıklı harfler','Kalp dekoru','Kırmızı halı','Romantik sahne düzeni'],'Sürpriz tekliflerde mekânın erişimi, kurulum süresi, ışık koşulları ve teklif saatini önceden konuşmak önemlidir. Konum ve düşündüğünüz sürpriz akışını paylaşarak teklif isteyebilirsiniz.'),
('baby-shower','Baby shower ve cinsiyet öğrenme','Minik bir mucizeye büyük bir kutlama.','Baby shower partisi ve cinsiyet öğrenme kutlamaları için pastel renkler, zincir balon, maket pasta ve sürpriz kutu seçenekleri.','baby-shower.webp','pink',['Baby shower konsepti','Zincir balon','Maket pasta','Cinsiyet öğrenme tahmin ve sürpriz kutusu'],'Pastel pembe ve mavi renklerin dışında tercih ettiğiniz tema ve renkleri de paylaşabilirsiniz. Sürpriz kutu ve tahmin kutusu gibi detayların kapsamını randevu sırasında ayrıca belirleyelim.'),
('dogum-gunu-organizasyonu','Doğum günü organizasyonu','Her yaşın kutlayacak bir hikâyesi var.','Doğum günü kutlamanıza uygun balon, fon ve dekor seçenekleriyle fotoğraf çekimine elverişli bir kutlama alanı hazırlayalım.','baby-shower.webp','peach',['Temaya uygun dekor','Zincir balon','Fotoğraf köşesi','Konsepte uygun renkler'],'Kutlama yaşını, mekânı ve istediğiniz temayı belirttiğinizde mevcut dekor seçenekleriyle uyumlu bir plan çıkarabiliriz. Özel figür ve aksesuarları teklif aşamasında teyit edelim.'),
('acilis-organizasyonu','Açılış organizasyonu','İşletmenizin ilk gününe yakışan karşılama.','Mağaza ve işletme açılışları için balon dekoru, karşılama alanı ve bistro masa seçenekleriyle davetinize uygun düzen.','bistro-masa.webp','gold',['Bistro masa kiralama','Balon dekoru','Karşılama alanı düzeni','Konsepte uygun detaylar'],'Açılış alanının giriş genişliği, misafir sayısı ve açık/kapalı mekân bilgisi masa ve süsleme yerleşimini etkiler. İşletmenizin renklerini ve açılış saatini paylaşın.'),
('bistro-masa-kiralama','Bistro masa kiralama','Davetlerinize şık ve pratik dokunuş.','Açılış, söz, nişan, doğum günü ve diğer etkinlikler için siyah, beyaz veya kırmızı örtülü bistro masa seçenekleri.','bistro-masa.webp','stone',['Bistro masalar','Siyah, beyaz, kırmızı örtüler','Etkinliğe uygun masa düzeni','Randevulu kiralama'],'Kaç masa gerektiğini, etkinliğin süresini, teslim ve kurulum adresini paylaşın. Müsaitlik, nakliye ve kiralama kapsamı teklif sırasında kesinleştirilir.'),
('gelin-yolu-dekorasyon','Gelin yolu ve dekorasyon','İlk adımınızdan itibaren büyüleyici.','Beyaz veya kırmızı perdeli giriş düzenleri, çiçek detayları ve kırmızı halı ile gelin yolu ve organizasyon alanı dekorasyonu.','gelin-yolu.webp','green',['Perdeli giriş düzeni','Çiçek detayları','Gelin yolu','Açık alan kurulum planı'],'Gelin yolunun uzunluğu ve zeminin durumu ile girişteki basamaklar yerleşimi etkiler. Kurulum alanını ve tercih ettiğiniz renkleri önceden paylaşmanız yeterli.'),
('sunnet-arabasi-susleme','Sünnet arabası süsleme','Küçük beyin büyük gününe yakışan araba.','Sünnet arabanız için balon, tül, taç ve maşallah detaylarıyla şık ve özel süsleme tasarımları.','sunnet-arabasi.webp','blue',['Balon süsleme','Tül ve kurdele detayları','Taç ve figür süsleri','Randevulu hizmet'],'Aracın modelini ve rengini, sünnet tarihini ve süslemenin yapılacağı adresi paylaşın. Renk ve figür seçenekleri ile süsleme saatini randevu sırasında birlikte netleştirelim.')
]
gallery=[
('kina-kirmizi.webp','Kırmızı kına fonu ve beyaz oturma grubu','kina'),
('kina-gece.webp','Kırmızı kına sahnesi ve siyah oturma grubu','kina'),
('kina-mavi.webp','Lacivert fon, ışıklar ve altın renkli puflar','kina'),
('kina-mor.webp','Mor ve altın renkli kına tahtı','kina'),
('kina-yesil.webp','Zümrüt yeşili dekor ve oturma grubu','kina'),
('kina-taht.webp','Kırmızı cibinlikli kına tahtı','kina'),
('nisan-krem.webp','Krem fon ve beyaz oturma grubu','nisan'),
('nisan-mavi.webp','Bahçede mavi beyaz fon düzeni','nisan'),
('evlilik-teklifi.webp','Işıklı Marry Me ve kalp dekoru','teklif'),
('gelin-yolu.webp','Kırmızı perdeli gelin yolu','dekor'),
('gelin-yolu-beyaz.webp','Beyaz perdeli bahçe yolu','dekor'),
('baby-shower.webp','Baby shower ve cinsiyet öğrenme konsepti','baby'),
('sunnet-arabasi.webp','Sünnet arabası süsleme konsepti','dekor'),
('bistro-masa.webp','Siyah, beyaz ve kırmızı bistro masa konsepti','dekor')]
districts={
'mamak':('Mamak','Mamak merkezli organizasyon taleplerinde ev, apartman bahçesi, salon veya açık hava alanı adresinizi ve mümkünse alan ölçüsünü paylaşın. Dar girişli alanlar için ekipmanın geçişini önceden planlayalım.'),
'cankaya':('Çankaya','Evde nişan, bahçe kutlaması veya işletme açılışı için mekânın yükleme alanı ve kurulum yapılabilecek zaman aralığını belirtin. Salon seçiminiz tamamlanmadıysa dekor konseptini ölçüye göre netleştirelim.'),
'kecioren':('Keçiören','Ev ve salon organizasyonlarında merdiven, asansör ve giriş genişliği gibi ayrıntılar dekor seçimini etkileyebilir. Kına tahtı, nişan fonu veya doğum günü dekorunu adresinize göre planlayalım.'),
'altindag':('Altındağ','Aile davetleri, söz törenleri veya özel kutlamalarda kullanılacak alanın fotoğrafını paylaşmanız yerleşim planını kolaylaştırır. Fotoğraf köşesi ile misafir alanının birbirini engellememesine dikkat edelim.'),
'yenimahalle':('Yenimahalle','Açılış organizasyonu ve bistro masa kiralama taleplerinde misafir sayısını ve giriş alanını belirtin. Kına ve nişan etkinliklerinde fon ve oturma grubunun ölçülerini mekâna uygun şekilde konuşalım.'),
'etimesgut':('Etimesgut','Site sosyal alanı, ev veya davet salonunda yapılacak kutlamalarda alanın kullanım izni, teslim saati ve dekorun kurulacağı zemini paylaşın. Tarihinize uygun seçenekleri birlikte görüşebiliriz.'),
'sincan':('Sincan','Kına gecesi, söz-nişan ve doğum günü için mekânın iç veya dış alan olduğunu belirtin. Nakliye, kurulum ve etkinlik bitiş saatinin teklif aşamasında birlikte belirlenmesi planlamayı kolaylaştırır.'),
'golbasi':('Gölbaşı','Bahçe ve açık hava etkinliklerinde hava koşulları, zemin ve elektrik erişimi dekor düzenini etkileyebilir. Gelin yolu, evlilik teklifi ve söz-nişan kurulumu için mekân bilgilerini paylaşın.'),
'pursaklar':('Pursaklar','Aile kutlamaları ve iş yeri açılışları için mekân adresiyle birlikte etkinlik saatinizi, misafir sayınızı ve tercih ettiğiniz dekoru paylaşın. Masa ve sahne düzenini buna göre değerlendirelim.')}
extra_districts='Akyurt, Ayaş, Bala, Beypazarı, Çamlıdere, Çubuk, Elmadağ, Evren, Güdül, Haymana, Kahramankazan, Kalecik, Kızılcahamam, Nallıhan, Polatlı ve Şereflikoçhisar'
faq=[
('Organizasyon fiyatı nasıl belirleniyor?','Etkinlik türü, tarih, konum, konsept, ekipman ve kurulum kapsamı fiyatı belirler. Net teklif için WhatsApp üzerinden bu bilgileri paylaşabilirsiniz.'),
('Hangi bölgelerde hizmet veriyorsunuz?','Mamak merkezli olarak Ankara ilçelerinden gelen talepleri değerlendiriyoruz. Adres ve tarih bilgisi ile kurulum uygunluğunu teyit edebilirsiniz.'),
('Ne kadar önce randevu almalıyım?','Jasmin Organizasyon randevulu çalışır. Tercih ettiğiniz tarih belli olur olmaz iletişime geçmeniz ekipman ve kurulum müsaitliğini kontrol etmemizi sağlar.'),
('Evde veya açık alanda organizasyon yapılabilir mi?','Mekânın ölçüleri, zemin, erişim ve açık hava koşullarına bağlı olarak uygun konsept seçenekleri görüşülebilir. Alanın fotoğrafını WhatsApp üzerinden paylaşabilirsiniz.'),
('Sadece ekipman kiralayabilir miyim?','Bistro masa kiralama hizmetimiz bulunmaktadır. Kına tahtı veya dekor ekipmanlarına yönelik ayrı kiralama kapsamını ve müsaitliği iletişimde teyit edebilirsiniz.')]

def href(page=''): return '/'+page.strip('/')+('/' if page.strip('/') else '')
def links(prefix=''):
    return '<a href="/">Ana Sayfa</a><a href="/hizmetler/">Hizmetler</a><a href="/#galeri">Galeri</a><a href="/hizmet-bolgeleri/">Hizmet Bölgeleri</a><a href="/#iletisim">İletişim</a>'
def brand(): return '<a class="brand" href="/" aria-label="Jasmin Organizasyon ana sayfa"><span class="mark">J</span><span><strong>Jasmin<span class="brand-dot">.</span></strong><small>ORGANİZASYON</small></span></a>'
def image(file,alt,cls='',eager=False):
    if (ASSETS/file).exists():
        small=file.replace('.webp','-800.webp')
        srcset=f'srcset="/assets/{small} 800w, /assets/{file} 1600w" sizes="(max-width:800px) {"100vw" if eager else "50vw"}, {"600px" if eager else "400px"}"' if (ASSETS/small).exists() else ''
        return f'<img class="{cls}" src="/assets/{file}" {srcset} alt="{esc(alt)}" decoding="async" {"fetchpriority=high" if eager else "loading=lazy"}>'
    if (ASSETS/'concept-hero.jpg').exists() and eager and file=='nisan-krem.webp':
        return '<img class="'+cls+'" src="/assets/concept-hero.jpg" alt="Krem ve şampanya tonlarında örnek konsept tasarımı" width="1536" height="1024" fetchpriority="high" decoding="async"><span class="concept-label">Temsili konsept görseli</span>'
    return f'<div class="photo-fallback {cls}" aria-hidden="true"><i></i><b></b><em>J</em><span>{esc(alt.split(" ve ")[0])}</span></div>'
def action(label='WhatsApp’tan teklif al',topic='organizasyon',cls='button'):
    return f'<a class="{cls}" href="{whatsapp(topic)}" target="_blank" rel="noopener">{label}</a>'
def faq_html(items=faq): return '<div class="faq">'+''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in items)+'</div>'
def card(s):
    slug,title,tag,desc,photo,tone,b,detail=s
    return f'<article class="service-card {tone}"><a class="card-media" href="/{slug}/" aria-label="{esc(title)}">{image(photo,title)}</a><div class="card-body"><h3><a href="/{slug}/">{esc(title)}</a></h3><p>{esc(desc)}</p><a class="text-link" href="/{slug}/">Hizmeti incele <span>↗</span></a></div></article>'
def crumbs(label,parent=None):
    return '<nav class="crumb" aria-label="Sayfa yolu"><a href="/">Ana Sayfa</a><span> / </span>'+ (f'<a href="{parent[0]}">{parent[1]}</a><span> / </span>' if parent else '')+f'<span aria-current="page">{esc(label)}</span></nav>'
def region_list(): return '<div class="districts">'+''.join(f'<a href="/{slug}-organizasyon/">{esc(name)}</a>' for slug,(name,_) in districts.items())+'</div>'
def footer():
    return f'''<footer class="footer"><div class="wrap footer-grid"><div>{brand()}<p>Mamak merkezli, Ankara genelinde özel gün ve davet organizasyonları.</p></div><div><h3>Hizmetler</h3>{''.join(f'<a href="/{s[0]}/">{s[1]}</a>' for s in services[:5])}</div><div><h3>Keşfet</h3><a href="/hizmetler/">Tüm hizmetler</a><a href="/hizmet-bolgeleri/">Hizmet bölgeleri</a><a href="/#galeri">Galeri</a><a href="/#sss">Sık sorulan sorular</a></div><div><h3>İletişim</h3><a href="tel:+905346092279">{PHONE}</a>{action("WhatsApp",cls="footer-wa")}<p>Mamak, Ankara<br>Randevulu çalışıyoruz.</p></div></div><div class="wrap footer-bottom"><span>© 2027 Jasmin Organizasyon</span><span>Özel günler, unutulmaz anılar.</span></div></footer><aside class="mobile-contact"><a href="tel:+905346092279">Telefonla ara</a>{action("WhatsApp",cls="mobile-wa")}</aside>'''
org={'@context':'https://schema.org','@type':'LocalBusiness','@id':BASE+'/#business','name':'Jasmin Organizasyon','url':BASE+'/','telephone':'+90 534 609 22 79','description':'Ankara Mamak merkezli özel gün organizasyonları ve bistro masa kiralama hizmeti.','address':{'@type':'PostalAddress','addressLocality':'Mamak','addressRegion':'Ankara','addressCountry':'TR'},'areaServed':{'@type':'AdministrativeArea','name':'Ankara'},'hasOfferCatalog':{'@type':'OfferCatalog','name':'Organizasyon hizmetleri','itemListElement':[{'@type':'Offer','itemOffered':{'@type':'Service','name':s[1],'url':BASE+'/'+s[0]+'/'}} for s in services]}}
def faq_json(items): return {'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in items]}
def schema_crumb(page,label,kind=None):
    parts=[('Ana Sayfa','/')]
    if kind=='service':parts.append(('Hizmetler','/hizmetler/'))
    if kind=='region':parts.append(('Hizmet Bölgeleri','/hizmet-bolgeleri/'))
    parts.append((label,href(page)))
    return {'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':BASE+p} for i,(n,p) in enumerate(parts)]}
pages=[]
def write(page,title,desc,content,structured=None,photo=None):
    path=href(page); canonical=BASE+path
    data=[org]+(structured or [])
    metadata=''.join('<script type="application/ld+json">'+json.dumps(x,ensure_ascii=False).replace('</','<\\/')+'</script>' for x in data)
    ogimage=f'<meta property="og:image" content="{BASE}/assets/{photo}"><meta name="twitter:card" content="summary_large_image">' if photo and (ASSETS/photo).exists() else '<meta name="twitter:card" content="summary">'
    document=f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{canonical}"><meta name="robots" content="index,follow,max-image-preview:large"><meta name="theme-color" content="#751e43"><meta property="og:locale" content="tr_TR"><meta property="og:type" content="website"><meta property="og:site_name" content="Jasmin Organizasyon"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canonical}">{ogimage}<meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(desc)}"><link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/style.css">{metadata}<script defer src="/assets/site.js"></script></head><body><a class="skip" href="#main">İçeriğe geç</a><div class="topbar"><div class="wrap"><span>Mamak, Ankara <span class="top-delimiter">·</span> Randevulu hizmet</span><a href="tel:+905346092279">{PHONE}</a></div></div><header class="header"><div class="wrap nav-wrap">{brand()}<button class="menu-toggle" aria-expanded="false" aria-controls="navigation" aria-label="Menüyü aç">☰</button><nav id="navigation" class="nav" aria-label="Ana menü">{links()}</nav>{action("Teklif al",cls="button nav-cta")}</div></header><main id="main">{content}</main>{footer()}</body></html>'''
    file=OUT/page/'index.html' if page else OUT/'index.html'
    file.parent.mkdir(parents=True,exist_ok=True);file.write_text(rebase(document),encoding='utf-8')
    pages.append(path)

def gallery_html():
    available=[g for g in gallery if (ASSETS/g[0]).exists()]
    if not available:
        return '<div class="gallery-empty"><span class="gallery-flower">✿</span><p>Konsept ve renk seçeneklerini görüşmek için bizimle iletişime geçebilirsiniz.</p>'+action("Konseptleri sor",topic="dekor konseptleri")+'</div>'
    return '<div class="filters" role="group" aria-label="Galeri kategorileri">'+''.join(f'<button data-filter="{key}" aria-pressed="{str(key=="all").lower()}">{label}</button>' for key,label in [('all','Tümü'),('kina','Kına'),('nisan','Söz & nişan'),('teklif','Evlilik teklifi'),('baby','Baby shower'),('dekor','Dekor & kiralama')])+'</div><div class="gallery-grid">'+''.join(f'<figure data-category="{cat}"><button class="gallery-photo" data-photo="/assets/{file}" data-caption="{esc(alt)}" aria-label="{esc(alt)} görselini büyüt">{image(file,alt)}</button><figcaption>{esc(alt)}</figcaption></figure>' for file,alt,cat in available)+'</div><dialog id="lightbox"><button class="close-lightbox" aria-label="Görseli kapat">×</button><img alt="" src=""><p></p></dialog>'

form='''<form class="quote-form" id="quote-form"><label>Organizasyon türü<select name="service" required><option value="">Seçiniz</option>'''+''.join(f'<option>{esc(s[1])}</option>' for s in services)+'''<option>Diğer</option></select></label><div class="form-row"><label>Etkinlik tarihi<input type="date" name="date"></label><label>İlçe<input name="district" placeholder="Örn. Mamak" required></label></div><label>İstekleriniz<textarea name="notes" rows="4" placeholder="Mekân, tema, misafir sayısı veya özel istekler…"></textarea></label><button class="button" type="submit">WhatsApp üzerinden teklif iste</button><small>Bilgileriniz sitede saklanmaz; WhatsApp mesajınız hazırlanır.</small></form>'''
home=f'''<section class="hero"><div class="wrap hero-grid"><div class="hero-copy"><p class="eyebrow"><span></span> ANKARA · MAMAK</p><h1>En güzel anlar,<br><em>Jasmin'le</em><br>unutulmaz olur.</h1><p>Davetlerinize zarafet katan kına, söz, nişan, evlilik teklifi ve özel gün organizasyonları. Her detay, size özel.</p><div class="actions">{action()}<a class="button outline" href="/hizmetler/">Hizmetlerimizi keşfet</a></div><div class="hero-note"><span>✦</span> Randevulu hizmet · Ankara ilçeleri</div></div><div class="hero-visual cream">{image("nisan-krem.webp","Krem fonlu nişan organizasyonu","hero-img",True)}<div class="hero-caption"><strong>Hayalinizdeki gün.</strong><span>Birlikte planlayalım.</span></div><span class="hero-seal">Jasmin<br><small>ORGANİZASYON</small></span></div></div></section>
<section class="service-strip"><div class="wrap strip-grid"><span>✦ Kişiye özel konseptler</span><span>✦ Ankara genelinde hizmet</span><span>✦ Dekor ve ekipman seçenekleri</span></div></section>
<section class="section wrap" id="hizmetler"><div class="section-title"><p class="eyebrow">HİZMETLERİMİZ</p><h2>Her özel güne <em>bir konsept.</em></h2><p>Hayatınızın önemli anlarına uygun dekor ve organizasyon seçeneklerimizi keşfedin.</p></div><div class="service-grid">{''.join(card(s) for s in services)}</div></section>
<section class="section concept-section"><div class="wrap concept-grid"><div class="concept-image wine">{image("kina-kirmizi.webp","Kırmızı kına fonu ve beyaz oturma grubu")}</div><div><p class="eyebrow">JASMİN'LE PLANLAYIN</p><h2>Detaylar bize,<br><em>anı size kalsın.</em></h2><p>Hayal ettiğiniz konsepti, etkinliğinize ve mekânınıza göre birlikte şekillendirelim. Renkler, dekorlar ve kurulum detaylarını randevunuzda netleştirelim.</p><ol class="steps"><li><b>Tanışalım</b><span>Tarih, ilçe ve etkinlik türünüzü konuşalım.</span></li><li><b>Konsepti seçelim</b><span>Tarzınıza uygun renkleri ve dekorları belirleyelim.</span></li><li><b>Planı netleştirelim</b><span>Müsaitlik, kapsam ve teklifinizi birlikte kesinleştirelim.</span></li></ol>{action("Randevu ve bilgi al")}</div></div></section>
<section class="section wrap" id="galeri"><div class="section-title"><p class="eyebrow">KONSEPT GALERİSİ</p><h2>İlham veren <em>detaylar.</em></h2><p>Etkinliğiniz için renk ve dekor seçeneklerine göz atın.</p></div>{gallery_html()}</section>
<section class="section region-section" id="bolgeler"><div class="wrap region-grid"><div><p class="eyebrow">HİZMET BÖLGELERİ</p><h2>Ankara'nın dört bir yanında<br><em>özel günler.</em></h2><p>Mamak merkezli Jasmin Organizasyon olarak Ankara ilçelerinden gelen özel gün taleplerini değerlendiriyoruz. Etkinlik adresinizi ve tarihinizi paylaşın.</p><a class="button outline" href="/hizmet-bolgeleri/">Tüm hizmet bölgeleri</a></div><div>{region_list()}</div></div></section>
<section class="section wrap" id="sss"><div class="section-title"><p class="eyebrow">SIK SORULAN SORULAR</p><h2>Merak ettikleriniz.</h2></div>{faq_html()}</section>
<section class="section contact-section" id="iletisim"><div class="wrap contact-grid"><div><p class="eyebrow">İLETİŞİM VE REZERVASYON</p><h2>Hayalinizdeki günü<br><em>birlikte planlayalım.</em></h2><p>Organizasyon türünü, tarihi ve konumu paylaşın; size uygun seçenekler için iletişime geçelim.</p><a class="phone-big" href="tel:+905346092279">{PHONE}</a><div class="contact-location">Mamak, Ankara · Randevulu hizmet</div></div>{form}</div></section>'''
write('', 'Ankara Organizasyon Firması | Mamak Jasmin Organizasyon','Ankara Mamak merkezli Jasmin Organizasyon: kına, söz, nişan, evlilik teklifi, baby shower, doğum günü, açılış ve bistro masa kiralama. Teklif alın.',home,[faq_json(faq)],'nisan-krem.webp')
write('hizmetler','Ankara Organizasyon Hizmetleri | Jasmin Organizasyon','Ankara Mamak’ta kına, nişan, evlilik teklifi, baby shower, doğum günü, açılış, gelin yolu ve bistro masa kiralama hizmetlerini keşfedin.',f'<section class="wrap section inner-intro">{crumbs("Hizmetler")}<p class="eyebrow">ANKARA ORGANİZASYON</p><h1>Özel günlerinize <em>özel hizmetler.</em></h1><p>Etkinliğinizin türüne uygun hizmeti seçin, konseptleri inceleyin ve tarih için teklif alın.</p><div class="service-grid">{''.join(card(s) for s in services)}</div></section>',[schema_crumb('hizmetler','Hizmetler')])
for s in services:
    slug,title,tag,desc,photo,tone,benefits,detail=s
    localfaq=[(f'Ankara {title.lower()} için nasıl teklif alabilirim?',f'Etkinlik tarihi, ilçe, mekân ve {title.lower()} için düşündüğünüz detayları WhatsApp üzerinden paylaşarak müsaitlik ve fiyat bilgisi alabilirsiniz.'),('Kurulum yeri ve saatini nasıl belirliyoruz?','Adres, mekân ölçüsü ve etkinlik saati görüşmede netleşir. Kurulum ve nakliye kapsamı teklif aşamasında teyit edilir.')]
    body=f'''<section class="wrap section service-hero">{crumbs(title,('/hizmetler/','Hizmetler'))}<div class="detail-grid"><div><p class="eyebrow">MAMAK · ANKARA</p><h1>Ankara {esc(title.lower())}</h1><p class="detail-tag">{esc(tag)}</p><p>{esc(desc)}</p><div class="actions">{action(topic=title)}<a class="button outline" href="tel:+905346092279">Telefonla ara</a></div></div><div class="detail-media {tone}">{image(photo,title,eager=True)}</div></div></section><section class="section soft"><div class="wrap info-grid"><div><h2>Konseptte neler var?</h2><ul class="ticks">{''.join('<li>'+esc(x)+'</li>' for x in benefits)}</ul></div><div><h2>Etkinliğinizi planlayalım.</h2><p>{esc(detail)}</p><p>Jasmin Organizasyon, Mamak merkezli olarak Ankara ilçelerinde randevulu talepleri değerlendirir.</p>{action("Fiyat ve müsaitlik sor",title)}</div></div></section><section class="section wrap"><h2>Sık sorulan sorular</h2>{faq_html(localfaq)}</section><section class="section soft"><div class="wrap"><h2>Diğer organizasyon hizmetleri</h2><div class="service-grid related">{''.join(card(x) for x in services if x[0]!=slug)}</div></div></section>'''
    schema={'@context':'https://schema.org','@type':'Service','name':title,'description':desc,'provider':{'@id':BASE+'/#business'},'areaServed':{'@type':'City','name':'Ankara'},'url':BASE+href(slug)}
    write(slug,f'Ankara {title.title()} | Mamak Jasmin',f'Ankara Mamak {title.lower()} hizmeti: {desc} Randevu ve fiyat için iletişime geçin.',body,[schema,schema_crumb(slug,title,'service'),faq_json(localfaq)],photo)
write('hizmet-bolgeleri','Ankara Organizasyon Hizmet Bölgeleri | Mamak Jasmin','Mamak merkezli Jasmin Organizasyon, Ankara ilçelerinde kına, nişan, evlilik teklifi ve özel gün organizasyon taleplerini değerlendirir.',f'''<section class="section wrap inner-intro">{crumbs("Hizmet Bölgeleri")}<p class="eyebrow">ANKARA GENELİ</p><h1>Ankara'da organizasyon<br><em>hizmet bölgelerimiz.</em></h1><p>Mamak merkezli organizasyon hizmetleri için etkinlik tarihi ve adresinizi paylaşın. İlçenizdeki kurulum müsaitliğini değerlendirelim.</p>{region_list()}<div class="prose"><h2>Diğer Ankara ilçeleri</h2><p>{extra_districts} için de talebinizi iletebilirsiniz. Ulaşım ve kurulum kapsamı tarih ve konuma göre teyit edilir.</p>{action("İlçeniz için teklif al")}</div><h2>Popüler hizmetler</h2><div class="service-grid">{''.join(card(s) for s in services)}</div></section>''',[schema_crumb('hizmet-bolgeleri','Hizmet Bölgeleri')])
for slug,(name,bodytext) in districts.items():
    page=slug+'-organizasyon'
    body=f'''<section class="section wrap inner-intro">{crumbs(name,('/hizmet-bolgeleri/','Hizmet Bölgeleri'))}<p class="eyebrow">ANKARA · {name.upper()}</p><h1>{esc(name)} organizasyon<br><em>hizmetleri.</em></h1><p>{esc(bodytext)}</p><div class="actions">{action("Teklif al",name+" organizasyon")}<a class="button outline" href="tel:+905346092279">Telefonla ara</a></div><h2 class="spaced">Kına, nişan ve özel günler</h2><div class="service-grid">{''.join(card(s) for s in services)}</div><div class="prose"><h2>Rezervasyon ve fiyat</h2><p>{esc(name)} organizasyon fiyatı; etkinlik, tarih, ekipman, nakliye ve kurulum kapsamına göre değişir. Mamak merkezli ekibimizle konumunuzu paylaşarak uygunluğu ve teklif detaylarını öğrenin.</p>{action("Müsaitliği öğren",name+" organizasyon")}</div><h2>Diğer ilçe sayfaları</h2>{region_list()}</section>'''
    write(page,f'{name} Organizasyon Firması | Ankara Jasmin',f'{name} kına, söz nişan, evlilik teklifi, doğum günü ve diğer özel gün organizasyonları. Adres ve tarih için Jasmin Organizasyon’dan teklif alın.',body,[schema_crumb(page,name,'region')])

OUT.joinpath('sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+BASE+p+'</loc></url>' for p in pages)+'</urlset>',encoding='utf-8')
OUT.joinpath('robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+BASE+'/sitemap.xml\n',encoding='utf-8')
OUT.joinpath('404.html').write_text(rebase('<!doctype html><html lang="tr"><meta charset="utf-8"><title>Sayfa bulunamadı | Jasmin Organizasyon</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/assets/style.css"><div class="wrap section"><h1>Sayfa bulunamadı.</h1><p>Aradığınız sayfa taşınmış olabilir.</p><a class="button" href="/">Ana sayfaya dön</a></div></html>'),encoding='utf-8')
print(f'{len(pages)} SEO sayfası oluşturuldu.')

