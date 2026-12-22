# SPDX-License-Identifier: MIT
"""Write the houseplant's one-line performance review to entry.txt.

The line is judged as a plant's appraisal of its owner: specific care
detail, flat workplace language, and a twist in the last words.
"""

import os

LINE = (
    "Performance concern: he bought my replacement in April, kept us "
    "both on the sill, and now waters whichever of us looks more "
    "likely to forgive him."
)


def main() -> None:
    # Grader runs the program with MAKEFUN_OUTPUT_DIR set; /output is
    # the documented fallback when it is not.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
