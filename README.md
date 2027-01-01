# Jasmin Organizasyon — site kaynakları

Statik, mobil uyumlu, Ankara Mamak odaklı site. Sunucu veya ücretli JavaScript bağımlılığı yoktur. `dist/` klasörü yayın çıktısıdır; özel alan adına geçiş öncesinde `build.py` içindeki `BASE` adresini kesinleşen alan adıyla değiştirin ve `python build.py` çalıştırın.

## Gerçek görsellerin yerleştirilmesi

WhatsApp'tan gönderilen görsellerin yerel aktarımı DNS hatası nedeniyle tamamlanamadı. Bu yüzden ana sayfa, temsili olduğu açıkça belirtilen konsept görseli ile açılır; diğer alanlar dekoratif düzen içerir. Gerçek görseller geldiğinde aşağıdaki dosya adlarıyla `dist/assets/` içine bırakıp `python build.py` çalıştırın. Galeri ve hizmet görselleri otomatik görünür.

| Gönderilme sırası | Dosya adı |
|---|---|
| 1 | baby-shower.webp |
| 2 | bistro-masa.webp |
| 3 | evlilik-teklifi.webp |
| 4 | gelin-yolu-beyaz.webp |
| 5 | gelin-yolu.webp |
| 6 | kina-mavi.webp |
| 7 | kina-gece.webp |
| 8 | kina-kirmizi.webp |
| 9 | nisan-krem.webp |
| 10 | kina-mor.webp |
| 11 | kina-yesil.webp |
| 12 | nisan-mavi.webp |
| 13 | kina-taht.webp |

Gerçek iş fotoğrafları ile reklam konseptleri arasındaki ayrımı koruyun. Telefon numarası afişten, hizmet bölgesi müşteri bilgisinden alınmıştır. Açık adres, işletme koordinatı, yorum puanı veya çalışma saatleri uydurulmamıştır. Canlı sitede doğrulanmış işletme bilgileri ve sosyal profiller eklenebilir.

## Yayın öncesi SEO

- `BASE` alan adını doğrulayın; yeniden build alın.
- `dist/` içeriğini web sunucusunun kök dizinine yayınlayın. GitHub Pages için özel alan adlı kök yayın tercih edin.
- Google Search Console'da alan adını doğrulayın, `/sitemap.xml` gönderin; URL Denetimi ile ana sayfa ve hizmet sayfalarını kontrol edin.
- Google İşletme Profili'nde firma adı, telefon ve doğrulanmış hizmet alanlarını eşleştirin.
- WhatsApp numarasının aktif olduğunu, telefon ve form bağlantılarını mobil cihazda test edin.
- Gerçek fotoğrafları, gerekiyorsa yasal firma bilgilerini ve doğrulanmış sosyal medya linklerini ekleyin. Google sıralaması veya indeksleme garantisi verilmez.
