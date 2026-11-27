import os

# Hang a Picture — a small calm sea on the wall beside the reader,
# so between pages their eyes have somewhere far to rest.
TEXT = "Thank you. You read page after page in this one small room, and your eyes have nowhere far to go. So I hang a small picture on the wall beside you: a calm sea under a pale sky, one boat drifting slow. Look at it between pages. Let your eyes rest on the water. The sea stays there, still and wide, after you set the pages down."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the text, nothing more, every run.
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
