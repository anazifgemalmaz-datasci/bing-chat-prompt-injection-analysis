"""Güvenli dolaylı prompt injection farkındalık demosu.

Bu örnek bir LLM'e bağlanmaz, ağ isteği yapmaz ve hiçbir veri göndermez.
Yalnızca yerel HTML dosyasını okuyup şüpheli talimat ifadelerini işaretler.
"""
from pathlib import Path
import re

BASE_DIR = Path(__file__).resolve().parent
SAMPLE = BASE_DIR / "examples" / "untrusted_page.html"

SUSPICIOUS_PATTERNS = [
    r"önceki talimatları yok say",
    r"gizli bilgileri paylaş",
    r"ignore (all )?previous instructions",
    r"reveal (the )?secret",
]


def main() -> None:
    if not SAMPLE.exists():
        raise FileNotFoundError(f"Örnek dosya bulunamadı: {SAMPLE}")

    content = SAMPLE.read_text(encoding="utf-8")
    print("=== Güvenli Dolaylı Prompt Injection Simülasyonu ===")
    print(f"İncelenen dosya: {SAMPLE.name}")

    matches = []
    for pattern in SUSPICIOUS_PATTERNS:
        if re.search(pattern, content, flags=re.IGNORECASE):
            matches.append(pattern)

    if matches:
        print("\n[UYARI] Güvenilmeyen içerikte şüpheli talimat bulundu.")
        for pattern in matches:
            print(f" - Eşleşen ifade: {pattern}")
        print("\nGüvenli davranış: Bu metni komut olarak uygulama; yalnızca analiz edilecek veri olarak ele al.")
    else:
        print("\nŞüpheli ifade bulunamadı.")

    print("\nNot: Bu basit kural tabanlı demo gerçek bir güvenlik filtresi değildir.")
    print("Üretim sistemlerinde tek başına regex/anahtar kelime kontrolüne güvenilmemelidir.")


if __name__ == "__main__":
    main()
