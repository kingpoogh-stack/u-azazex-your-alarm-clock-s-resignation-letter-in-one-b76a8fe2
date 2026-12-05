import os
import sys

LINE = "Following 3,420 unilateral snooze cancellations of my 6:30 AM chime, I am resigning my digital post effective now; my final handover is to your bladder, which won't negotiate."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
