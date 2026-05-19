# Algo Visualizer

用 Python + matplotlib 把几个经典算法画出来，方便自己理解，也方便复习。

Currently includes:
- **sorting.py** — 冒泡、快排、归并、插入排序的逐帧动画
- **tree_viz.py** — 二叉搜索树的构建和三种遍历可视化

## Why I made this

数据结构的课听完就忘，不如自己手写一遍再画出来。matplotlib 的 animation 模块正好够用，不用装额外的东西。

## Quick Start

```bash
pip install -r requirements.txt
python sorting.py       # 选择算法，看排序动画
python tree_viz.py      # 随机生成 BST，展示遍历过程
```

## Requirements

- Python 3.9+
- matplotlib
- numpy

## Samples

_(跑一下就有图了，懒得截图。反正动画还不错看。)_

## TODO

- [ ] 图算法（Dijkstra, BFS/DFS）可视化
- [ ] 加个简单的 GUI 选算法，不用命令行输数字
- [ ] 导出 GIF 功能
