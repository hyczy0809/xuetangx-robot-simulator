# 第一讲：Python 机器人仿真

在 Ubuntu 下用 Python 模拟机器人沿直线前进，记录位置和电量。基础版在低电量时停机，作业 1.2 加入障碍检测、警告日志和轨迹图。

在仓库根目录运行：

```bash
python3 robot_sim.py --baseline   # 课堂基础版
python3 robot_sim.py              # 作业 1.2 避障版
```

运行后可打开 `out/trajectory.svg` 查看轨迹。Ubuntu 终端别名见[配置文件](bash/aliases.bash)。
