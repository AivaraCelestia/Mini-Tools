from pathlib import Path
import csv
import sys


def temizle_csv(kaynak: Path) -> Path:
    hedef = kaynak.with_name(f"{kaynak.stem}_temiz{kaynak.suffix}")

    with kaynak.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        satirlar = list(reader)

    if not satirlar:
        raise ValueError("CSV dosyasi bos.")

    baslik = [hucre.strip() for hucre in satirlar[0]]
    gorulen = set()
    temiz_satirlar = [baslik]

    bos_atlanan = 0
    tekrar_atlanan = 0

    for satir in satirlar[1:]:
        temiz_satir = [hucre.strip() for hucre in satir]

        if not any(temiz_satir):
            bos_atlanan += 1
            continue

        anahtar = tuple(hucre.lower() for hucre in temiz_satir)
        if anahtar in gorulen:
            tekrar_atlanan += 1
            continue

        gorulen.add(anahtar)
        temiz_satirlar.append(temiz_satir)

    with hedef.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(temiz_satirlar)

    print(f"Girdi satir sayisi (baslik haric): {len(satirlar) - 1}")
    print(f"Bos satir atlandi: {bos_atlanan}")
    print(f"Tekrarlayan satir atlandi: {tekrar_atlanan}")
    print(f"Cikti kaydedildi: {hedef}")
    return hedef


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanim: python csv_temizle.py <dosya_yolu.csv>")
        sys.exit(1)

    kaynak_yol = Path(sys.argv[1]).expanduser().resolve()
    if not kaynak_yol.is_file():
        print("Gecerli bir CSV dosyasi bulunamadi.")
        sys.exit(1)

    temizle_csv(kaynak_yol)