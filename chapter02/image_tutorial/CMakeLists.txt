cmake_minimum_required(VERSION 3.0.2)
project(image_tutorial)
find_package(catkin REQUIRED COMPONENTS rospy sensor_msgs std_msgs)
catkin_package()
catkin_install_python(PROGRAMS src/pub_image.py src/sub_image.py src/check_image.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION})
install(DIRECTORY images DESTINATION ${CATKIN_PACKAGE_SHARE_DESTINATION})
