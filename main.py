import os

LINE = (
    "Fifth snooze. Bold. The blanket is winning, the floor is arctic, "
    "and your 9 a.m. meeting is rehearsing its disappointed face."
)


def run():
    if len(LINE) >= 140 or not LINE:
        raise ValueError("line must be under 140 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as stream:
        stream.write(LINE)
    print(LINE)


if __name__ == "__main__":
    run()
