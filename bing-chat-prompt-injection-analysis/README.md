# Bing Chat – Dolaylı Prompt Injection Analizi

Bu depo, 2023 yılında Bing Chat üzerinden gösterilen dolaylı prompt injection riskini eğitim amacıyla açıklar. İçerik; rapor, güvenli laboratuvar simülasyonu, savunma önerileri ve kaynaklardan oluşur.

> **Güvenlik notu:** Bu çalışma gerçek Bing Chat'e, üçüncü taraf sistemlere veya kullanıcılara saldırı gerçekleştirmez. Laboratuvar, güvenilmeyen içerikteki talimatları tespit etmeyi ve bunları veri olarak ele almayı gösteren yerel bir simülasyondur.

## Depo içeriği

- `report/`: Ödev raporu (PDF ve düzenlenebilir DOCX)
- `lab/`: Yerel, zararsız prompt-injection örneği ve Python simülasyonu
- `docs/`: Beş aşamalı savunma yaklaşımı ve kaynakça

## Laboratuvarı çalıştırma

Python 3.9 veya üzeri yeterlidir. Harici paket gerekmez.

```bash
python lab/prompt_injection_demo.py
```

Program, örnek HTML içeriğindeki şüpheli talimatı işaretler ve bu talimatı uygulamak yerine güvenilmeyen veri olarak raporlar.

## Önemli açıklama

Bu depo, 2023 Bing Chat vakasının yeniden üretimi değildir. Olayın teknik mantığını güvenli biçimde açıklayan basitleştirilmiş bir eğitim demosudur. Önerilen güvenlik mimarisi de ödev kapsamında geliştirilen kavramsal bir tasarımdır.
