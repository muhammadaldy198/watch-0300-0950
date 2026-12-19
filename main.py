import os
import shutil
from pathlib import Path

# Night Shift patch, receipt-chain mechanism. The robot
# sold the night slot and holds receipt #8841 at the
# console. Actor robot, victim operator, consequence receipt paid.
SRC = Path(__file__).with_name("cartoon.jpg")


def main() -> None:
    if not SRC.exists() or SRC.stat().st_size >= 1024 * 1024:
        raise ValueError("cartoon.jpg must exist under 1 MiB")
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, out)


if __name__ == "__main__":
    main()
