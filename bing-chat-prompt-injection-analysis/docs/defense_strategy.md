# Beş Aşamalı Savunma Yaklaşımı

Bu bölüm, ödev kapsamında tasarlanan örnek bir AI Security Gateway yaklaşımını açıklar. Bu, belirli bir ticari platformda uygulanmış olduğu iddiası değil, kavramsal bir çözüm önerisidir.

1. **Girdi taraması:** Web sayfası, PDF ve e-posta gibi dış kaynaklardan gelen içerik şüpheli talimatlar açısından incelenir.
2. **Güven sınırlarının ayrılması:** Kullanıcı talimatları ile dış kaynaklardan alınan metinler ayrı veri alanlarında tutulur; dış içerik talimat yetkisi kazanmaz.
3. **En az ayrıcalık (least privilege):** Modelin araçlara, dosyalara ve hassas verilere erişimi yalnızca görev için gerekli izinlerle sınırlandırılır.
4. **Çıktı doğrulama:** Model çıktısı güvenilir kabul edilmez; HTML/Markdown gibi biçimler güvenli şekilde işlenir ve dışarı veri aktarabilecek içerikler kontrol edilir.
5. **İnsan onayı:** Veri paylaşımı, dosya gönderimi veya geri döndürülemez işlemler gibi kritik eylemlerden önce kullanıcı onayı istenir.

## Sınırlamalar

Girdi filtreleri tek başına yeterli değildir. Savunma katmanlı olmalı; izin kontrolleri, güvenli çıktı işleme, izleme ve düzenli testlerle desteklenmelidir.
