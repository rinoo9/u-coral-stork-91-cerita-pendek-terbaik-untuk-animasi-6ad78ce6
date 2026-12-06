"""Entry program for the short-story bounty.

Writes one complete short story (a night-bus driver, an old man, and a
paper boat) to /output/entry.txt. Stdlib only.
"""

import os

STORY = (
    "Mara drove the last bus through the city at 2 a.m., when the streets "
    "belonged to foxes and paper bags. Every stop was empty except the last "
    "one, where an old man in a yellow raincoat always waited, holding a "
    "paper boat. He never spoke. He only set the boat on the seat beside him "
    "and watched the city slide past. For three years Mara wondered why. "
    "Then one rainy night the boat was gone, and the man was crying. 'She "
    "used to fold them,' he said. 'My daughter. Every storm, she'd fold a "
    "boat and we'd race it down the gutter.' He opened his palm: one last "
    "square of paper, soft as a moth. Mara pulled the bus over, folded the "
    "boat with him, and they set it on the flooded road. It sailed under "
    "the streetlights, past the sleeping windows, all the way to the sea."
)


def main():
    text = STORY.strip()
    if not text or len(text) > 1000:
        raise SystemExit("error: story must be 1-1000 chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(out_path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("error: written file does not match the story")
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
