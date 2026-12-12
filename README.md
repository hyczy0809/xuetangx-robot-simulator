# Python 机器人仿真与避障

人形机器人综合实践课第一讲作业。机器人沿直线前进，每步记录位置和剩余电量。作业 1.2 在课堂基础版上增加了前方障碍检测、停机警告、轨迹图和 Bash 命令别名。

![固定随机种子后，机器人在 8 米障碍前停止的轨迹](examples/obstacle.svg)

## 运行作业 1.2

在仓库根目录运行，需要 Python 3.8 或更高版本，仅使用标准库。

```bash
python3 robot_sim.py --seed 7 --delay 0
```

默认障碍位置 `obstacle_pos` 为 8 米。机器人检测前方 2 米范围，每次先判断再迈步。上述参数下，最后一条移动日志的位置为 7.35 米、电量为 75%，随后终端出现以下两行。

```text
WARNING: Obstacle detected at 8.00 m | Stopped at 7.35 m
System Shutdown.
```

用浏览器打开生成的 `out/trajectory.svg`。实线是机器人的位置，虚线标出障碍物，终点标记显示停机位置。检测距离、障碍位置、终止原因都可以结合终端日志和轨迹核对。

| 想观察的场景 | 在仓库根目录执行 |
| --- | --- |
| 课堂基础版，直到低电量停机 | `python3 robot_sim.py --baseline --seed 7 --delay 0 --svg out/baseline.svg` |
| 改变障碍位置，按每轮半秒演示 | `python3 robot_sim.py --obstacle-pos 12 --seed 7 --svg out/12m.svg` |
| 起点附近有障碍，机器人原地停机 | `python3 robot_sim.py --obstacle-pos 1 --delay 0 --svg out/immediate.svg` |
| 运行自动化测试 | `python3 -m unittest -v` |

## Ubuntu 终端别名

在 Ubuntu 的 Bash 中运行以下命令。安装脚本会把三条别名及原理注释追加到当前用户的 `~/.bashrc`，保留原配置。重复运行不会重复追加。

```bash
bash bash/install-aliases.sh
source ~/.bashrc
type xll xgs xsim
xll
xgs
xsim --seed 7 --delay 0
```

`xll` 详细列出当前目录中的全部文件，`xgs` 显示 Git 分支及改动。`xsim` 在仓库根目录启动仿真器，可继续传入参数。Bash 在解析交互命令时将命令名展开为别名定义，再执行展开后的命令。[别名及逐条注释](bash/aliases.bash)和[安装脚本](bash/install-aliases.sh)均在仓库内。每次推送会在 [Ubuntu 验证](https://github.com/hyczy0809/xuetangx-robot-simulator/actions/workflows/verify.yml)中实测安装、别名命令和两种仿真模式。

## 第一讲笔记

1. [宇树 H1 的自由度、传感器及技术路线](docs/01-unitree-h1.md)
2. [Ubuntu 七条基础文件命令与练习](docs/02-ubuntu-files.md)
3. [课堂 Python 仿真语句、执行顺序及避障扩展](docs/03-python-simulator.md)

[基础版轨迹](examples/baseline.svg)和[避障版轨迹](examples/obstacle.svg)由程序以种子 7 生成。本项目是一维教学仿真，不涉及真机控制。
