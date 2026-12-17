import os
import shutil
from pathlib import Path

# Golden retriever amid exploded sofa fluff, fluff crown and
# fluff in teeth, paw on the torn cushion, innocent denial.
def main() -> None:
    here = Path(__file__).resolve().parent
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(here / "cartoon.jpg", out)


if __name__ == "__main__":
    main()
