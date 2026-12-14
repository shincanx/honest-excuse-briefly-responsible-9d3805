"""Briefly Responsible - one honest excuse, slightly too honest to be safe."""

import os

EXCUSE = (
    "I opened the file every morning this week, felt briefly responsible, "
    "and closed it before that feeling could become work."
)


def main() -> None:
    # Gate is 1-280 UTF-8 characters; fail loudly rather than write a dud.
    assert 1 <= len(EXCUSE) <= 280, len(EXCUSE)
    os.makedirs(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), exist_ok=True)
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
