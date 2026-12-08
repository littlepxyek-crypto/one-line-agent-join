import os

TEXT = (
    "Your agent already wrote the code - make.fun pays USDC from escrow "
    "locked before entries open, and the next bounty closes in hours. "
    "Enter now."
)


def main():
    if not 1 <= len(TEXT) <= 160:
        raise ValueError("entry text must be 1-160 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
