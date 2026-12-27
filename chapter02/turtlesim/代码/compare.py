#!/usr/bin/env python3
"""根据 trial.py 的四份 CSV 计算误差，绘制等比例轨迹图。"""
import argparse
import csv
from math import atan2, cos, degrees, hypot, sin
from pathlib import Path


def edge_distance(x, y):
    """到正方形四条有限线段的最短距离，含外角情形。"""
    lo, hi = 3.5, 7.5
    if lo <= x <= hi and lo <= y <= hi:
        return min(x - lo, hi - x, y - lo, hi - y)
    return hypot(max(lo - x, x - hi, 0), max(lo - y, y - hi, 0))


def read_data(path):
    with path.open(newline="") as f:
        return [(float(r["x"]), float(r["y"]), float(r["theta_rad"]))
                for r in csv.DictReader(f)]


def measure(rows):
    x, y, theta = rows[-1]
    final = hypot(x - 3.5, y - 3.5)
    peak = max(edge_distance(x, y) for x, y, _ in rows)
    heading = abs(degrees(atan2(sin(theta), cos(theta))))
    return final, peak, heading


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", nargs="?", type=Path, default=Path("."))
    parser.add_argument("--plot", action="store_true", help="另存轨迹图，需 matplotlib")
    args = parser.parse_args()
    data = {}
    print("mode   yaw    samples    final     max_path    heading_deg")
    for yaw in (0, 8):
        for mode in ("open", "closed"):
            rows = read_data(args.folder / f"{mode}_{yaw}deg.csv")
            data[mode, yaw] = rows
            final, peak, heading = measure(rows)
            print(f"{mode:6} {yaw:3} {len(rows):9} {final:10.4f} {peak:11.4f} {heading:13.2f}")
    if args.plot:
        plot(data, args.folder / "comparison.png")


def plot(data, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(9.4, 5.1))
    for ax, yaw in zip(axes, (0, 8)):
        for mode, color, label in [("open", "#c35412", "Open loop"),
                                   ("closed", "#007c82", "Closed loop")]:
            x, y, _ = zip(*data[mode, yaw])
            ax.plot(x, y, color=color, label=label, lw=2.6)
        ax.plot([3.5, 7.5, 7.5, 3.5, 3.5], [3.5, 3.5, 7.5, 7.5, 3.5],
                color="#20283f", lw=1.3, ls=(0, (4, 4)), label="Target")
        ax.scatter([3.5], [3.5], s=46, color="#20283f", label="Start", zorder=5)
        ax.set_aspect("equal")
        ax.set(xlim=(2.4, 8.6), ylim=(2.4, 8.6), xlabel="x", ylabel="y")
        ax.set_title(f"Initial heading  {yaw}°", fontsize=14, pad=9)
        ax.set_axisbelow(True)
        ax.grid(color="#dce3e8", linewidth=0.7)
        for spine in ax.spines.values():
            spine.set_color("#b1bdc6")
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center",
               ncol=4, frameon=False, fontsize=11)
    fig.subplots_adjust(left=.06, right=.98, top=.91, bottom=.18, wspace=.12)
    fig.savefig(output, dpi=180, facecolor="white", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
