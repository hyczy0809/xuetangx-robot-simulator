#!/usr/bin/env python3
"""开环画正方形。控制器只发速度，不订阅位姿。"""
from math import pi

import rospy
from geometry_msgs.msg import Twist


def move(pub, speed, turn, seconds):
    cmd = Twist()
    cmd.linear.x = speed
    cmd.angular.z = turn
    rate = rospy.Rate(50)
    for _ in range(round(seconds * 50)):
        if rospy.is_shutdown():
            return
        pub.publish(cmd)
        rate.sleep()


def main():
    rospy.init_node("open_loop")
    pub = rospy.Publisher("/turtle1/cmd_vel", Twist, queue_size=1)
    while not rospy.is_shutdown() and pub.get_num_connections() == 0:
        rospy.sleep(0.02)
    try:
        for edge in range(4):
            if rospy.is_shutdown():
                break
            rospy.loginfo("Edge %d: forward 2 s, turn left 1 s", edge + 1)
            move(pub, 2.0, 0.0, 2.0)     # 2 × 2 = 4 个坐标单位
            move(pub, 0.0, pi / 2, 1.0)  # 逆时针转 90 度
    finally:
        pub.publish(Twist())
        rospy.sleep(0.1)


if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass
