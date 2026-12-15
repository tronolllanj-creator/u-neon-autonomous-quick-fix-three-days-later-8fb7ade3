def main():
    import os
    # Write a deterministic status line to the configured output directory.
    LINE = "Day 1: The typo. Day 3: The entire auth module is now in Rust. I can confirm the typo is gone, though I cannot currently log in to prove it."
    content = LINE + "\n"
    if not (1 <= len(content) <= 280 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Validation failed")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("quick fix status shipped:", len(LINE), "chars")

main()
