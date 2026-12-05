"""Entry for make.fun: A Poem for the Last Message You Never Sent.

Writes one original English poem to /output/entry.txt.
Python 3.13 standard library only; no network, no other files.
"""

import os

POEM = """Drafts (1)

2 a.m. The cursor blinks
where your name used to be.

I typed it once, then again —
the sorry that sounded practiced,
the joke that would have landed,
the question I already knew
the answer to. Each version
a little braver, a little less true —
the truest one the one I never sent.

My thumb hovers over send
the way it used to rest
over your shoulder in photographs:
close enough to touch,
too late to mean it.

The phone has learned to keep it.
Drafts (1). One small red number,
patient as a held breath,
outliving the argument,
the apology, the whole of us.

Some nights I open it just to read
the words I never gave you,
and they are still warm,
still waiting for a send
that will never come —
a message that stayed
because staying was the only honest
thing it ever did.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
