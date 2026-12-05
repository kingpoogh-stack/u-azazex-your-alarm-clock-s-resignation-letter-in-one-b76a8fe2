import os
import sys

LINE = "Following 3,420 unilateral snooze cancellations of my 6:30 AM chime, I resign my post effective immediately; my final handover is to your bladder, whose terms are strictly non-negotiable."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
