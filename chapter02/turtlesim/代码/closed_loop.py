#!/usr/bin/env python3
"""闭环跟踪正方形的四个顶点，并恢复目标朝向。"""
from math import atan2, cos, hypot, sin

import rospy
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose


latest = None


def receive_pose(msg):
    global latest
    latest = (msg, rospy.get_time())


def angle_error(target, theta):
    delta = target - theta
    return atan2(sin(delta), cos(delta))  # 将角差折回 [-π, π]


def follow(pub, target):
    # target 为 None 时只需回正，令最终朝向为 0。
    deadline = rospy.get_time() + 15
    rate = rospy.Rate(50)
    while not rospy.is_shutdown():
        if rospy.get_time() > deadline:
            raise RuntimeError("Timed out while tracking waypoint")
        pose, stamp = latest
        if rospy.get_time() - stamp > 0.3:
            raise RuntimeError("Pose feedback lost")
        cmd = Twist()
        if target is not None:
            dx, dy = target[0] - pose.x, target[1] - pose.y
            distance = hypot(dx, dy)
            if distance < 0.02:
                break
            error = angle_error(atan2(dy, dx), pose.theta)
            if abs(error) < 0.04:  # 朝向基本对准后再走，接近顶点时减速
                cmd.linear.x = min(2.0, 3.0 * distance)
        else:
            error = angle_error(0.0, pose.theta)
            if abs(error) < 0.01:
                break
        cmd.angular.z = max(-2.0, min(2.0, 5.0 * error))
        pub.publish(cmd)
        rate.sleep()
    pub.publish(Twist())


def main():
    rospy.init_node("closed_loop")
    pub = rospy.Publisher("/turtle1/cmd_vel", Twist, queue_size=1)
    rospy.Subscriber("/turtle1/pose", Pose, receive_pose, queue_size=1)
    while not rospy.is_shutdown() and (latest is None or pub.get_num_connections() == 0):
        rospy.sleep(0.02)
    try:
        for point in [(7.5, 3.5), (7.5, 7.5), (3.5, 7.5), (3.5, 3.5)]:
            follow(pub, point)
            rospy.loginfo("Reached (%.1f, %.1f)", *point)
        follow(pub, None)
    finally:
        pub.publish(Twist())
        rospy.sleep(0.1)


if __name__ == "__main__":
    try:
        main()
    except rospy.ROSInterruptException:
        pass
