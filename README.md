[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/InfoScout-X/64-maze/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/InfoScout-X/64-maze/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz: Fastest Python Solver Wins

- 比赛：64-Maze Blitz: Fastest Python Solver Wins
- slug：`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`
- 奖金：$2
- 截止：2026-12-15 09:00（北京时间）
- 入口：`main.py`（Python 3.13，标准库）

## 解法思路

读 `/input/<id>.in`（T 个迷宫，每图 R C + R 行 `.`/`#`/`S`/`E`），写 `/output/<id>.out`（每图最少步数，不可达为 -1）。

- 双向 BFS：从 S 和 E 两端按层交替扩展，相遇即得最短路；开阔图比单向 BFS 少探约一半格子。
- 网格压成一维 bytes，`#` 为墙；邻居用下标 ±1/±C 判断，不越界、不穿墙。
- 不可达时两端前沿耗尽即返回 -1。

## 本地测试

kit 全部 3 个公开用例输出与参考答案一致（p1-practice 55ms，cap 750ms）；
另做 200 组随机迷宫与朴素 BFS 逐项对照，全部一致；120×120 全开阔图 34ms。详见 RESULTS.md。
