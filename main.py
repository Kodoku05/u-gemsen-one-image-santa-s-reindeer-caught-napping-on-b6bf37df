#!/usr/bin/env python3
"""One Image: Santa's Reindeer Caught Napping on the Job.

The artwork (entry.png, 1024x1024 JPEG bytes) was produced at build
time in the recorded builder session: a chubby reindeer fast asleep
on its back in the rooftop snow, harness half on with straps tangled
around one antler, while Santa stands by the loaded, waiting sleigh
holding a ringing alarm clock. This graded program is stdlib-only:
it copies the committed artwork to /output/entry.png and verifies
the gate (non-empty, at most 1 MiB).
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576  # 1 MiB gate


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        print("entry.png missing beside main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(source)
    if size == 0 or size > MAX_BYTES:
        print(f"entry.png is {size} bytes, outside the 1 MiB gate",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.png"
    shutil.copyfile(source, target)
    written = os.path.getsize(target)
    if written != size:
        print(f"copy truncated: {written} of {size} bytes",
              file=sys.stderr)
        return 1
    print(f"wrote {target} ({written} bytes, 1024x1024 gate image)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
