"""Copy the bundled broadsheet image to the output directory."""

import os
import shutil
from pathlib import Path


def main() -> None:
    # The image ships beside this program; copying keeps both runs identical.
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
