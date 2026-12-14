"""Write the winning late excuse string to entry.txt with /output fallback."""

import os

SENTENCE = "Stepped in dog shit right outside my door, washed my shoe, and now I'm questioning every life choice leading to today."

def main():
    target_dir = "/output"
    file_path = os.path.join(target_dir, "entry.txt")
    
    try:
        os.makedirs(target_dir, exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except (PermissionError, OSError):
        file_path = "entry.txt"
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)

if __name__ == "__main__":
    main()
