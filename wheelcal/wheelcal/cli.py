import argparse
import csv
from .core import Speed, calibrate


def main():
    parser = argparse.ArgumentParser(description="Calibrate a forward roll and optionally replay ticks")
    parser.add_argument("metres", type=float)
    parser.add_argument("left", type=int)
    parser.add_argument("right", type=int)
    parser.add_argument("--csv")
    parser.add_argument("--window", type=float, default=0.25)
    args = parser.parse_args()
    try:
        scales = calibrate(args.metres, args.left, args.right)
        speed = Speed(*scales, args.window)
        print("metres/count  left=%.9f  right=%.9f" % scales)
        if args.csv:
            with open(args.csv, newline="") as stream:
                print("time_s,speed_m_s")
                for row in csv.DictReader(stream):
                    t = float(row["time_s"])
                    result = speed.update(t, int(row["left"]), int(row["right"]))
                    if result is not None:
                        print(f"{t:.6f},{result:.6f}")
    except (ValueError, KeyError, OSError, TypeError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
