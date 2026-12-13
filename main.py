import os

ENTRY = "Home take on the amber-woody profile: 18ml perfumer's alcohol, 1.2ml Iso E Super, 0.8ml Ambroxan (10% dilution), 0.5ml ethyl maltol (10%), 0.3ml hedione, 0.2ml saffron accord, 0.1ml jasmine absolute; rest 2 weeks in the dark, shake daily. Sweet, airy, expensive-smelling — not the original, just its confident cousin."


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
