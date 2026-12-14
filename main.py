"""Write the product-photo prompt formula entry to /output/entry.txt."""
import pathlib

def main() -> None:
    text = pathlib.Path(__file__).with_name("ENTRY.txt").read_text(encoding="utf-8")
    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")
    print(f"Product Photo Prompt Formula: {len(text)} chars, {len(text.split())} words.")

if __name__ == "__main__":
    main()
