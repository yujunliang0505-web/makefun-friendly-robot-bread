from pathlib import Path
import shutil

root = Path(__file__).parent
src = root / "assets" / "friendly-robot-baking-bread.png"
for out_dir in (Path("/output"), root / "output"):
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, out_dir / "entry.png")
        print(out_dir / "entry.png")
        break
    except OSError:
        continue
