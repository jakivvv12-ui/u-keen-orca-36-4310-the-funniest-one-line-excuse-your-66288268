import os

TEXT = "I'm not slow; I'm giving the beans a moment to accept it's Monday before I grind their dreams at nine bars."

def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 160
    out = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
