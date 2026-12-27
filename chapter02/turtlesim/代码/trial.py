#!/usr/bin/env python3
"""设置同一起点，另起进程运行控制器，独立记录实测轨迹。"""
import argparse
import csv
from math import atan2, cos, degrees, hypot, radians, sin
from pathlib import Path
import subprocess
import sys

import rospy
from std_srvs.srv import Empty
from turtlesim.msg import Pose
from turtlesim.srv import TeleportAbsolute


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["open", "closed"])
    parser.add_argument("--yaw", type=float, default=0, help="初始朝向（度）")
    args = parser.parse_args()
    rospy.init_node("trial_recorder")
    for service in ("/reset", "/clear", "/turtle1/teleport_absolute"):
        rospy.wait_for_service(service, timeout=5)
    rospy.ServiceProxy("/reset", Empty)()
    teleport = rospy.ServiceProxy("/turtle1/teleport_absolute", TeleportAbsolute)
    teleport(3.5, 3.5, radians(args.yaw))
    rospy.sleep(0.2)
    rospy.ServiceProxy("/clear", Empty)()

    # 记录器只负责测量，不会把位姿传给开环控制器。
    rows = []
    start = rospy.get_time()

    def record(pose):
        rows.append((rospy.get_time() - start, pose.x, pose.y, pose.theta))

    sub = rospy.Subscriber("/turtle1/pose", Pose, record, queue_size=10)
    rospy.sleep(0.3)
    if not rows:
        raise RuntimeError("No /turtle1/pose messages received")
    script = Path(__file__).with_name(args.mode + "_loop.py")
    subprocess.run([sys.executable, str(script)], check=True, timeout=90)
    rospy.sleep(0.25)
    sub.unregister()

    output = Path(f"{args.mode}_{args.yaw:g}deg.csv")
    with output.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["time_s", "x", "y", "theta_rad"])
        writer.writerows(rows)

    _, x, y, theta = rows[-1]
    error = hypot(x - 3.5, y - 3.5)
    yaw_error = abs(degrees(atan2(sin(theta), cos(theta))))
    print(f"Goal (3.500, 3.500)   End ({x:.3f}, {y:.3f})")
    print(f"Position error: {error:.4f}   Heading error: {yaw_error:.2f} deg")
    print(f"Saved {len(rows)} samples to {output}")


if __name__ == "__main__":
    main()
