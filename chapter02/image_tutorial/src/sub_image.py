#!/usr/bin/env python3
"""回调只保留最新帧，主线程负责显示，按 q 退出。"""
import cv2
import rospy
from cv_bridge import CvBridge, CvBridgeError
from sensor_msgs.msg import Image


def main():
    rospy.init_node("sub_image")
    bridge = CvBridge()
    latest = None

    def receive(msg):
        nonlocal latest
        try:
            latest = bridge.imgmsg_to_cv2(msg, desired_encoding="bgr8")
        except CvBridgeError as err:
            rospy.logerr("Conversion failed: %s", err)
            return
        rospy.loginfo("Received #%d  %dx%d %s", msg.header.seq,
                      msg.width, msg.height, msg.encoding)

    rospy.Subscriber("/camera/image", Image, receive, queue_size=1,
                     buff_size=2**24)
    try:
        while not rospy.is_shutdown():
            if latest is not None:
                cv2.imshow("Subscriber - /camera/image", latest)
            if cv2.waitKey(20) & 0xff == ord("q"):
                break
            rospy.sleep(0.01)
    finally:
        cv2.destroyAllWindows()


if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass
