# Why this line wins: concrete detail (the spending summary), a vivid
# everyday scenario (opening your bank app), and a twist that escalates
# from "yikes" to the app giving up on you entirely by logging you out.
import os

ENTRY = "My bank app sent me a spending summary that just said 'yikes' — then logged me out."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
