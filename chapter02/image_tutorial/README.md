# 作业 2.1　图像发布与订阅

实验环境为 Ubuntu 20.04、ROS 1 Noetic、Python 3。已配置 ROS 软件源时，可用以下命令补齐依赖。在 image_tutorial 的上级目录执行。

```bash
sudo apt install ros-noetic-ros-core ros-noetic-turtlesim ros-noetic-rqt-graph \
  ros-noetic-cv-bridge python3-opencv python3-rospkg build-essential
source /opt/ros/noetic/setup.bash
mkdir -p ~/catkin_ws/src
cp -r image_tutorial ~/catkin_ws/src/
cd ~/catkin_ws
chmod +x src/image_tutorial/src/*.py
catkin_make
source devel/setup.bash
```

每个新终端先执行 `source ~/catkin_ws/devel/setup.bash`。在图形桌面下分别打开终端，按顺序运行以下命令。

```bash
roscore
rosrun image_tutorial pub_image.py
rosrun image_tutorial sub_image.py
rosrun rqt_graph rqt_graph
```

在 rqt_graph 选择 Nodes/Topics (active)。可在新终端执行 `rostopic info /camera/image` 和 `rosrun image_tutorial check_image.py` 检查连接和接收图像。默认发布 images/turtle.png，若替换图片，给发布和校验命令追加相同的 `_file:=/绝对路径/图片.png`。在显示窗口按 q 退出订阅。

## 海龟控制

保持 roscore 运行。另开两个终端分别运行 `rosrun turtlesim turtlesim_node` 和 `rosrun turtlesim turtle_teleop_key`，在后一个终端按方向键。按 Ctrl+C 退出键盘控制后执行以下命令。

```bash
rosservice call /reset
timeout 4s rostopic pub -r 10 /turtle1/cmd_vel \
  geometry_msgs/Twist '{linear: {x: 2.4}, angular: {z: 1.2}}'
rostopic echo -n 1 /turtle1/pose
```

`timeout` 在 4 秒后停止发布，返回码 124 属于预期。海龟会在最后一条速度指令超时后停止。
