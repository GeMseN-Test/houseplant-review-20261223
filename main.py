# SPDX-License-Identifier: MIT
"""Write the houseplant's one-line performance review to entry.txt.

Rebuild for the final round: the plant files a calm annual review and
the twist lands in the last words — the fern it envies is plastic.
"""

import os

LINE = (
    "Annual review: for 36 straight Sundays he watered the fern "
    "beside me and left me dry; someone should tell him which of "
    "us is plastic."
)


def main() -> None:
    # Grader sets MAKEFUN_OUTPUT_DIR; /output is the fallback.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
