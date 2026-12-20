"""World's Worst Guard Dog: The Snack Heist — wordless image entry.

The scene: a huge golden guard dog stands on its hind legs in a moonlit
kitchen, tongue out and beaming with dopey pride, holding a sack wide
open while a tiny smug raccoon on the counter drops a cookie into it,
one paw raised in triumph. Cheese, chips, pretzels and an open cookie
jar litter the counter. The dog is not failing at guarding; it is
actively, enthusiastically helping. No text anywhere in the image.
"""

import os
import shutil

TITLE = "Boosted by Security"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")
    print(TITLE)


if __name__ == "__main__":
    main()
