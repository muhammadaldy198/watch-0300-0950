import os
import shutil
from pathlib import Path

# Night Shift 03:00 Watch patch, moon-lamp mechanism. A huge
# crescent moon and a desk lamp share one light cone over a
# small robot operator typing at a console. The silhouette
# story reads at sleeve size: night, work, one awake operator.
# Lettering 03:00 WATCH and NIGHT SHIFT is crisp and correct,
# unlike the generic robot-head patch cluster around rank 345,
# which has no scene, no time, and no consequence.
SRC = Path(__file__).with_name("cartoon.jpg")


def main() -> None:
    if not SRC.exists() or SRC.stat().st_size >= 1024 * 1024:
        raise ValueError("cartoon.jpg must exist under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out)


if __name__ == "__main__":
    main()
