#!/usr/bin/env python3
"""从功能包读取本地图片，以 1 Hz 发布彩色图像。"""
from pathlib import Path

import cv2
import rospkg
import rospy
from cv_bridge import CvBridge
from sensor_msgs.msg import Image


def main():
    rospy.init_node("pub_image")
    package = Path(rospkg.RosPack().get_path("image_tutorial"))
    path = rospy.get_param("~file", str(package / "images" / "turtle.png"))
    frame = cv2.imread(path, cv2.IMREAD_COLOR)
    if frame is None:
        rospy.logfatal("Cannot read image: %s", path)
        raise SystemExit(1)

    publisher = rospy.Publisher("/camera/image", Image, queue_size=1)
    msg = CvBridge().cv2_to_imgmsg(frame, encoding="bgr8")
    rate = rospy.Rate(1)
    while not rospy.is_shutdown():
        msg.header.stamp = rospy.Time.now()
        publisher.publish(msg)
        rospy.loginfo("Sent %dx%d %s", msg.width, msg.height, msg.encoding)
        rate.sleep()


if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass
