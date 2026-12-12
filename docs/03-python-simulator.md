# 从课堂 Python 语句到仿真器运行流程

对应视频 1.3《Python 编程基础》及第一讲课件第 40–44 页。课堂用一个数字表示机器人在直线上的位置，下表按执行顺序整理了关键语句。代码是根据课件示例整理的等价写法。

| 阶段 | 关键语句 | 执行结果 |
| --- | --- | --- |
| 准备 | `import time`、`import random` | 分别控制循环节拍、模拟单步位移的随机误差 |
| 初始化 | `robot_name = "robot_1"`、`position = 0`、`battery_level = 100.0`、`is_running = True` | 保存机器人的名称、起点、电量和运行标志 |
| 定义移动函数 | `def move_forward(current_pos, speed):` | 定义一步位移计算。此时尚未移动 |
| 计算下一位置 | `return current_pos + speed + random.uniform(-0.1, 0.1)` | 调用函数时才计算。在这个教学模型中 `speed` 表示每轮的名义位移 |
| 开始循环 | `while is_running:` | 每轮先检查状态 |
| 判断低电量 | `if battery_level < 20:` | 成立时输出低电量警告，把运行标志置为假并用 `break` 退出 |
| 执行动作 | `position = move_forward(position, 1.5)`、`battery_level -= 5.0` | 前进约 1.5 m，扣除 5 个百分点电量 |
| 打印与等待 | `print(f"Pos: {position:.2f} m, Battery: {battery_level}%")`、`time.sleep(0.5)` | 位置保留两位小数。等待半秒，然后回到循环开头 |
| 结束 | `print("System Shutdown.")` | 循环退出后打印一次停机消息 |

**读懂一个边界条件**　基础版的条件是严格小于 20。电量正好 20% 时仍允许走一步，扣到 15%，下一轮才报警停机。因此，从 100% 开始能移动 17 次。位置带有噪声，每次的最终位置可以不同。

**作业 1.2 改在哪里**　保留上述流程，在电量检查之后、移动之前加上障碍判断。如果 `0 <= obstacle_pos - position <= 2.0`，程序打印警告并停在当前位置。这一轮不再扣电或更新位置。2 米是本实现选择的检测距离，大于单步可能的最大位移 1.6 米，因此前进时不会跨过未检测到的障碍。每轮的位置记录用于绘制轨迹，图中的最后一段水平线表示收到停机指令后位置未变。

可用仓库根目录下的 `python3 robot_sim.py --baseline --seed 7 --delay 0` 观察课堂基础行为，再去掉 `--baseline` 运行带障碍的版本。`--seed 7` 固定每一步的随机误差，方便对照，`--delay 0` 只省去实际等待。
