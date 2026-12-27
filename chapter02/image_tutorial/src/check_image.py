#!/usr/bin/env python3
"""抽取三帧，与发布端使用的本地 PNG 逐通道比较。"""
from pathlib import Path

import cv2
import rospkg
import rospy
from cv_bridge import CvBridge
from sensor_msgs.msg import Image


def main():
    rospy.init_node("check_image")
    package = Path(rospkg.RosPack().get_path("image_tutorial"))
    path = rospy.get_param("~file", str(package / "images" / "turtle.png"))
    expected = cv2.imread(path, cv2.IMREAD_COLOR)
    if expected is None:
        raise SystemExit("Cannot read reference file: " + path)
    bridge = CvBridge()
    for _ in range(3):
        msg = rospy.wait_for_message("/camera/image", Image, timeout=5)
        received = bridge.imgmsg_to_cv2(msg, "bgr8")
        if received.shape != expected.shape:
            raise SystemExit("Image sizes differ")
        error = int(cv2.absdiff(expected, received).max())
        print(f"Frame {msg.header.seq}   max pixel difference = {error}")
        if error:
            raise SystemExit("Different pixel values")


if __name__ == "__main__":
    main()
