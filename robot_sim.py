"""一维教学仿真。仅使用 Python 标准库。"""
import argparse
import math
import random
import time
from dataclasses import dataclass
from pathlib import Path

STEP = 1.5
NOISE = 0.1
DETECTION_RANGE = 2.0
ROBOT_NAME = "robot_1"


@dataclass(frozen=True)
class State:
    tick: int
    position: float
    battery: int
    status: str


def move_forward(current_pos, speed, rng):
    return current_pos + speed + rng.uniform(-NOISE, NOISE)


def simulate(obstacle_pos, rng):
    """每轮感知、判断，然后决定是否更新位置和电量。"""
    position, battery = 0.0, 100
    tick = 0
    yield State(tick, position, battery, "start")
    while True:
        tick += 1
        if battery < 20:
            yield State(tick, position, battery, "low_battery")
            return
        # 最大单步 1.6 m，小于检测距离。每步移动之前检查就不会跨过障碍。
        if obstacle_pos is not None and 0 <= obstacle_pos - position <= DETECTION_RANGE:
            yield State(tick, position, battery, "obstacle")
            return
        position = move_forward(position, STEP, rng)
        battery -= 5
        yield State(tick, position, battery, "moving")


def trajectory_svg(states, obstacle_pos):
    """横轴为控制轮次，纵轴为一维位置。停止帧也画出来。"""
    end = states[-1]
    ceiling = max(5, 5 * math.ceil((end.position + 2) / 5))
    if obstacle_pos is not None and obstacle_pos <= ceiling + 5:
        ceiling = max(ceiling, 5 * math.ceil(obstacle_pos / 5))
    x = lambda t: 75 + 620 * t / max(1, end.tick)
    y = lambda p: 275 - 180 * p / ceiling
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 350" role="img" aria-labelledby="title desc">',
             '<title id="title">机器人运动轨迹</title>',
             '<desc id="desc">横轴为控制轮次，纵轴为机器人位置，圆点表示最终停止位置。</desc>',
             '<rect width="760" height="350" rx="16" fill="#f4f8fa"/>',
             '<g font-family="sans-serif" fill="#163f4a">',
             '<text x="30" y="38" font-size="24" font-weight="bold">机器人运动轨迹</text>',
             '<text x="30" y="68" font-size="14">位置（米）</text>']
    reason = "检测到障碍物" if end.status == "obstacle" else "低电量"
    lines.append(f'<text x="730" y="38" text-anchor="end" font-size="15">{reason}停机 · {end.position:.2f} m · 电量 {end.battery}%</text>')
    for n in range(5):
        pos = n * ceiling / 4
        lines.extend([f'<path d="M75 {y(pos):.1f} H695" stroke="#cbdbdf"/>',
                      f'<text x="65" y="{y(pos)+4:.1f}" text-anchor="end" font-size="12">{pos:g}</text>'])
    if obstacle_pos is not None:
        if obstacle_pos <= ceiling:
            oy = y(obstacle_pos)
            lines.append(f'<path id="obstacle" d="M75 {oy:.1f} H695" stroke="#a1470a" stroke-dasharray="6 4"/>')
        lines.append(f'<text x="730" y="68" text-anchor="end" font-size="14" fill="#8a400a">障碍物位置 {obstacle_pos:g} m</text>')
    points = " ".join(f"{x(s.tick):.1f},{y(s.position):.1f}" for s in states)
    lines.append(f'<polyline id="trajectory" points="{points}" fill="none" stroke="#087a76" stroke-width="4" stroke-linejoin="round"/>')
    for s in states:
        if end.tick <= 10 or s.tick % 3 == 0 or s.tick == end.tick:
            lines.append(f'<text x="{x(s.tick):.1f}" y="299" text-anchor="middle" font-size="12">{s.tick}</text>')
    lines.append(f'<circle id="stop" cx="{x(end.tick):.1f}" cy="{y(end.position):.1f}" r="6" fill="#933e0b"/>')
    lines.append('<text x="385" y="328" text-anchor="middle" font-size="14">控制轮次</text></g></svg>')
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--baseline", action="store_true", help="运行课堂基础版，关闭障碍检测")
    mode.add_argument("--obstacle-pos", type=float, default=8.0, help="前方障碍物位置，单位 m（默认 8）")
    parser.add_argument("--seed", type=int, help="固定随机种子，方便复现")
    parser.add_argument("--delay", type=float, default=0.5, help="步间等待秒数（默认 0.5）")
    parser.add_argument("--svg", type=Path, default=Path("out/trajectory.svg"), help="输出轨迹图路径")
    args = parser.parse_args()
    if not all(math.isfinite(v) and v >= 0 for v in (args.obstacle_pos, args.delay)):
        parser.error("障碍物位置和等待时间必须为非负有限数值")
    obstacle_pos = None if args.baseline else args.obstacle_pos
    states = []
    for state in simulate(obstacle_pos, random.Random(args.seed)):
        states.append(state)
        if state.status == "start":
            print(f"[{ROBOT_NAME}] System Start | Pos: 0.00 m | Battery: 100%")
        elif state.status == "moving":
            print(f"Status: Moving | Pos: {state.position:.2f} m | Battery: {state.battery}%")
            time.sleep(args.delay)
        elif state.status == "obstacle":
            print(f"WARNING: Obstacle detected at {obstacle_pos:.2f} m | Stopped at {state.position:.2f} m")
        else:
            print(f"WARNING: Low Battery! | Battery: {state.battery}%")
    print("System Shutdown.")
    args.svg.parent.mkdir(parents=True, exist_ok=True)
    args.svg.write_text(trajectory_svg(states, obstacle_pos), encoding="utf-8")
    print(f"轨迹图已保存到 {args.svg}")


if __name__ == "__main__":
    main()
