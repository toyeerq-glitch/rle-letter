import os
from operator import getitem


class Runs(dict):
    """Short expansions for one letter, indexed by decimal bytes."""

    def __missing__(self, count):
        return self.letter * int(count)


def decode(data):
    letters = data.translate(None, b"0123456789\n")
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    separators = bytes.maketrans(alphabet.encode(), b" " * 26)
    counts = data.translate(separators).split()
    if len(letters) < 1024:
        return "".join([chr(c) * int(n) for c, n in zip(letters, counts)]).encode("ascii")

    # The output limit bounds the mean count at ten for a full line.
    # Build only short runs so a rare, very long run never inflates the table.
    table = [None] * ord("a")
    keys = [str(n).encode() for n in range(1, 32)]
    for letter in alphabet:
        row = Runs({key: letter * n for n, key in enumerate(keys, 1)})
        row.letter = letter
        table.append(row)
    rows = map(table.__getitem__, letters)
    return "".join(map(getitem, rows, counts)).encode("ascii")


def main():
    source = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name, = os.listdir(source)
    with open(os.path.join(source, name), "rb") as stream:
        result = decode(stream.read())
    if not os.path.isdir(target):
        os.makedirs(target, exist_ok=True)
    with open(os.path.join(target, name[:-3] + ".out"), "wb") as stream:
        stream.write(result)
        stream.write(b"\n")


if __name__ == "__main__":
    main()
