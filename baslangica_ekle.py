"""ekran.py'yi Windows açılışına ekler. Bir kez çalıştır."""
import os
from pathlib import Path

hedef = Path(__file__).with_name("ekran.py").resolve()
baslangic = Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs/Startup"
(baslangic / "gunun_ayeti.pyw").write_text(
    f"import runpy\nrunpy.run_path({str(hedef)!r}, run_name='__main__')\n", encoding="utf-8")
print("Eklendi:", baslangic / "gunun_ayeti.pyw")
