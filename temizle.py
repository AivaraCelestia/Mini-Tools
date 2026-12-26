from pathlib import Path
import shutil
import sys

KATEGORILER = {
    "Görseller": {".png", ".jpg", ".jpeg", ".webp", ".gif"},
    "Belgeler": {".pdf", ".docx", ".xlsx", ".csv", ".txt", ".md"},
    "Arşivler": {".zip", ".rar", ".7z"},
    "Kod": {".py", ".html", ".css", ".js", ".json"},
    "Videolar": {".mp4", ".mkv", ".avi"},
    "Müzik": {".mp3", ".wav", ".flac"},
}

def kategori_bul(uzanti: str) -> str:
    uzanti = uzanti.lower()
    for klasor, uzantilar in KATEGORILER.items():
        if uzanti in uzantilar:
            return klasor
    return "Diger"

def tara(hedef: Path):
    plan = []
    for item in hedef.iterdir():
        if item.is_file() and item.name != Path(__file__).name:
            klasor = kategori_bul(item.suffix)
            plan.append((item, hedef / klasor / item.name))
    return plan

def uygula(plan: list[tuple[Path, Path]]):
    for kaynak, hedef_yol in plan:
        hedef_yol.parent.mkdir(parents=True, exist_ok=True)
        if hedef_yol.exists():
            continue
        shutil.move(str(kaynak), str(hedef_yol))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanim: python temizle.py <klasor_yolu> [--uygula]")
        sys.exit(1)

    hedef = Path(sys.argv[1]).expanduser().resolve()
    if not hedef.is_dir():
        print("Gecerli bir klasor degil.")
        sys.exit(1)

    uygula_modu = "--uygula" in sys.argv
    plan = tara(hedef)

    if not plan:
        print("Tasinacak dosya bulunamadi.")
        sys.exit(0)

    print(f"Bulunan dosya sayisi: {len(plan)}")
    for kaynak, hedef_yol in plan:
        print(f"  {kaynak.name}  -->  {hedef_yol.parent.name}/")

    if uygula_modu:
        uygula(plan)
        print("Tamamlandi.")
    else:
        print("\nOnizleme modu. Tasimak icin sonuna --uygula ekle.")