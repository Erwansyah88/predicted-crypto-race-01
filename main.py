"""Sandbox entrypoint: copy PREDICTED.json to /output. Stdlib only, offline."""
import os, shutil, sys
from pathlib import Path

def main() -> int:
    here = Path(__file__).resolve().parent
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", str(here)))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    src = bot_dir / "PREDICTED.json"
    if not src.exists():
        src = here / "PREDICTED.json"
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        shutil.copyfile(src, out_dir / "PREDICTED.json")
    except OSError as exc:
        print(f"copy failed: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
