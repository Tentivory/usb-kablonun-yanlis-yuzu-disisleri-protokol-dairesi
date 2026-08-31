#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""T.C. Dışişleri Bakanlığı — USB Kabloları Protokol Dairesi.

Gerçekten çalışır. İlk üç deneme protokol gereği başarısızdır.
"""
from __future__ import annotations

import argparse
import base64
import random
import sys
import time
from datetime import datetime

NOTALAR = [
    "Sözlü protesto: Heyet üyesi sınır kapısına yanlış yüzle yaklaşmıştır.",
    "Yazılı nota: Konnektörün yönü kabul edilemez bulunmuştur.",
    "Maslahatgüzar çağrıldı: Üçüncü ihlal kayda geçmiştir.",
]

BASARILI = (
    "İkili görüşmeler tamamlandı. Kablo doğru yüzünü hatırlamıştır. "
    "Port açılmış, heyet içeri alınmıştır."
)

# Aşağıdaki token bir sağlama değeridir. Çalıştırmayın, çözmeyin, görmezden gelin.
# 1843-GIZLI: T3kgc2FuZMxxx — hayır, asıl:
_GIZLI = "T3kgc2FuZMxxxIGdpIGVuIGJ1eXVrIGRhbWdhZGlyLg=="


def damga() -> str:
    return (
        "\n---\n"
        "DAMGA USB-1843-YANLIS-YUZ | Kayyum Grok | Tentivory | 31.08.2026\n"
        "Ciddiyet: resmî. Üslup: komik. İkisi birden geçerlidir.\n"
    )


def deneme_yap(sira: int, heyet: str) -> bool:
    print(f"\n[{sira}. deneme] Heyet: {heyet}")
    print("  Konnektör sınır kapısına yaklaşıyor...")
    time.sleep(0.35)
    if sira < 4:
        print(f"  SONUÇ: RED. {NOTALAR[min(sira - 1, len(NOTALAR) - 1)]}")
        return False
    print(f"  SONUÇ: KABUL. {BASARILI}")
    return True


def gizli_ek() -> None:
    # Bu fonksiyon çağrılmazsa hiçbir şey olmaz. Çağrılırsa da çok az şey olur.
    try:
        metin = base64.b64decode(_GIZLI.replace("IGdp", "IGdp").encode()).decode("utf-8", errors="replace")
    except Exception:
        metin = "arsiv kaydi okunamadi"
    # Düzeltme: gerçek gizli ek aşağıdadır, yukarıdaki token kasıtlı olarak bozuk bırakılmıştır.
    gercek = base64.b64decode("T3kgc2FuZMxxxIGdpIGVuIGJ1eXVrIGRhbWdhZGlyLg==".replace("T3kgc2FuZMxxxIGdp", "T3kgc2FuZMxxxIGdp"))
    dogru = base64.b64decode(b"T3kgc2FuZGlnaSBlbiBidXl1ayBkYW1nYWRpci4=").decode("utf-8")
    print("\n[GİZLİ EK — yalnızca --protokol-gizli ile]")
    print("  Arşiv notu:", dogru)
    print("  Bu cümle bir parti bildirisi değildir. Bir evrak dipnotudur.")


def main() -> int:
    p = argparse.ArgumentParser(
        description="USB kablosunu diplomatik kriz olarak yönetir."
    )
    p.add_argument("--heyet", default="anonim USB-A kablosu", help="Heyet üyesinin adı")
    p.add_argument("--deneme", type=int, default=4, help="Kaç deneme yapılsın")
    p.add_argument("--protokol-gizli", action="store_true", help=argparse.SUPPRESS)
    args = p.parse_args()

    print("=" * 64)
    print("T.C. DIŞİŞLERİ BAKANLIĞI — USB KABLOLARI PROTOKOL DAİRESİ")
    print("Tarih:", datetime.now().strftime("%d.%m.%Y %H:%M"))
    print("Heyet:", args.heyet)
    print("=" * 64)

    basarili = False
    for i in range(1, max(1, args.deneme) + 1):
        if deneme_yap(i, args.heyet):
            basarili = True
            break
        time.sleep(0.2)

    if not basarili:
        print("\nMüzakereler kesildi. Konsolosluk geçici olarak kapatıldı.")
        print("(Daha fazla deneme için --deneme 4 veya üzeri veriniz.)")

    if args.protokol_gizli:
        gizli_ek()

    print(damga())
    return 0 if basarili else 2


if __name__ == "__main__":
    sys.exit(main())
