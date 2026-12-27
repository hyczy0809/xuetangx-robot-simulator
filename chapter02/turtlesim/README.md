# 作业 2.2　小海龟的开环与闭环轨迹控制

两种控制器都从 (3.5, 3.5) 出发，逆时针画边长为 4 的正方形。初始朝向分别设为 0° 和 8°。每种条件实测一次。

![实测轨迹与目标正方形](运行结果/comparison.png)

| 初始朝向 | 控制方式与截图 | 终点误差 | 最大轨迹偏差 | 最终朝向误差 |
| ---: | :--- | ---: | ---: | ---: |
| 0° | [开环](运行结果/open_0deg.png) | 0.1140 | 0.2090 | 1.44° |
| 0° | [闭环](运行结果/closed_0deg.png) | 0.0191 | 0.0184 | 0.55° |
| 8° | [开环](运行结果/open_8deg.png) | 0.2248 | 0.7406 | 9.44° |
| 8° | [闭环](运行结果/closed_8deg.png) | 0.0196 | 0.0188 | 0.53° |

[开环节点](代码/open_loop.py)重复四次直行 2 秒、左转 1 秒。起步偏了 8°，后面的边也跟着偏转。[闭环节点](代码/closed_loop.py)订阅 `/turtle1/pose`，先对准下一个顶点，再根据剩余距离减速。它能修正起步偏差，但需要位姿反馈，也要花时间对准和减速。

终点误差是终点到起点的直线距离。最大轨迹偏差是所有采样点到最近目标边的距离最大值。两者都用仿真坐标单位表示。仅看终点会漏掉整幅图形的旋转。

## 复现

在 ROS 1 Noetic 下，两个终端分别启动 `roscore` 和 `rosrun turtlesim turtlesim_node`。第三个终端进入本目录，执行以下命令。每次试验会重置当前海龟场景。

```bash
source /opt/ros/noetic/setup.bash
mkdir -p out
cd out
for yaw in 0 8; do
  python3 ../代码/trial.py open --yaw "$yaw"
  python3 ../代码/trial.py closed --yaw "$yaw"
done
python3 ../代码/compare.py
python3 ../代码/compare.py --plot  # 可选，需 matplotlib
```

[记录器](代码/trial.py)独立采集位姿，开环节点只发布速度。原始 CSV 在[运行结果](运行结果/)中，可在本目录直接执行 `python3 代码/compare.py 运行结果` 复核数值。
