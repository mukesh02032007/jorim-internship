import time
import argparse
from pathlib import Path
from PIL import Image
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

BASE = Path(__file__).parent
SRC = BASE / "images"
DST = BASE / "resized"
DST.mkdir(exist_ok=True)

def resize(args):
    path, width, quality = args
    try:
        with Image.open(path) as img:
            img.thumbnail((width, width))
            if img.mode in ("RGBA", "P"):
                img = img.convert("RGB")
            out = DST / f"{path.stem}.jpg"
            img.save(out, "JPEG", quality=quality)
        return f"OK {path.name}"
    except Exception as e:
        return f"FAIL {path.name}: {e}"

def run_benchmark(executor_cls, tasks, label):
    start = time.perf_counter()
    with executor_cls(max_workers=4) as ex:
        list(ex.map(resize, tasks))
    elapsed = time.perf_counter() - start
    print(f"{label}: {elapsed:.2f}s")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--width", type=int, default=800)
    parser.add_argument("--quality", type=int, default=85)
    args = parser.parse_args()

    files = [p for p in SRC.iterdir() if p.suffix.lower() in {".jpg", ".jpeg", ".png", ".webp"}]
    tasks = [(p, args.width, args.quality) for p in files]
    print(f"Benchmarking on {len(tasks)} images...")

    run_benchmark(ThreadPoolExecutor, tasks, "Threads")
    run_benchmark(ProcessPoolExecutor, tasks, "Processes")