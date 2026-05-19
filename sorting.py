"""
排序算法可视化
用 matplotlib animation 把排序过程逐帧画出来。
"""

import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import random
import sys


def bubble_sort(arr):
    """冒泡排序 generator，每轮 yield 当前数组状态"""
    n = len(arr)
    data = arr.copy()
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
            yield data.copy(), j, j + 1  # 高亮正在比较的位置
        if not swapped:
            break
    yield data.copy(), -1, -1  # 结束信号


def insertion_sort(arr):
    """插入排序"""
    data = arr.copy()
    for i in range(1, len(data)):
        key = data[i]
        j = i - 1
        while j >= 0 and data[j] > key:
            data[j + 1] = data[j]
            j -= 1
            yield data.copy(), j + 1, i
        data[j + 1] = key
        yield data.copy(), j + 1, -1
    yield data.copy(), -1, -1


def quick_sort(arr, low=0, high=None):
    """快排 - 递归 + generator（用栈模拟递归）"""
    if high is None:
        high = len(arr) - 1
    data = arr.copy()
    stack = [(0, len(data) - 1)]

    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        pivot = data[(lo + hi) // 2]
        i, j = lo, hi
        while i <= j:
            while data[i] < pivot:
                i += 1
            while data[j] > pivot:
                j -= 1
            if i <= j:
                data[i], data[j] = data[j], data[i]
                yield data.copy(), i, j
                i += 1
                j -= 1
        stack.append((lo, j))
        stack.append((i, hi))

    yield data.copy(), -1, -1


def merge_sort(arr):
    """归并排序 - 迭代版，方便可视化"""
    data = arr.copy()
    n = len(data)
    width = 1
    while width < n:
        for i in range(0, n, 2 * width):
            left = data[i : i + width]
            right = data[i + width : i + 2 * width]
            merged = []
            l = r = 0
            while l < len(left) and r < len(right):
                if left[l] <= right[r]:
                    merged.append(left[l])
                    l += 1
                else:
                    merged.append(right[r])
                    r += 1
            merged.extend(left[l:])
            merged.extend(right[r:])
            for k, val in enumerate(merged):
                data[i + k] = val
            yield data.copy(), i, i + 2 * width
        width *= 2
    yield data.copy(), -1, -1


# 算法注册表
ALGOS = {
    "1": ("冒泡排序 Bubble Sort", bubble_sort),
    "2": ("插入排序 Insertion Sort", insertion_sort),
    "3": ("快速排序 Quick Sort", quick_sort),
    "4": ("归并排序 Merge Sort", merge_sort),
}


def run_visualizer(algo_name, algo_func):
    # 生成随机数据
    N = 50
    arr = [random.randint(1, 100) for _ in range(N)]

    fig, ax = plt.subplots(figsize=(10, 5))
    fig.canvas.manager.set_window_title(algo_name)

    bars = ax.bar(range(N), arr, color="#6b8e6b", width=0.85)
    ax.set_title(algo_name, fontsize=14, fontweight="bold")
    ax.set_xlim(-1, N)
    ax.set_ylim(0, max(arr) + 5)
    ax.set_xticks([])

    # 统计比较/交换次数（大概算一下）
    stats_text = ax.text(0.02, 0.96, "", transform=ax.transAxes, fontsize=10, verticalalignment="top")

    gen = algo_func(arr)
    step_count = [0]  # 用 list 包装以便在闭包里修改

    def update(frame):
        try:
            state, h1, h2 = next(gen)
            step_count[0] += 1
        except StopIteration:
            return bars

        for i, (bar, val) in enumerate(zip(bars, state)):
            bar.set_height(val)
            # 恢复默认颜色
            bar.set_color("#6b8e6b")

        # 高亮正在操作的元素
        if h1 >= 0 and h1 < N:
            bars[h1].set_color("#e07b5a")
        if h2 >= 0 and h2 < N:
            bars[h2].set_color("#e07b5a")

        stats_text.set_text(f"Steps: {step_count[0]}")
        return bars

    ani = animation.FuncAnimation(
        fig, update, frames=None, repeat=False, interval=30, cache_frame_data=False
    )
    plt.tight_layout()
    plt.show()


def main():
    print("=" * 45)
    print("  排序算法可视化  |  Sorting Visualizer")
    print("=" * 45)
    for key, (name, _) in ALGOS.items():
        print(f"  [{key}] {name}")
    print("  [q] 退出")

    while True:
        choice = input("\n选一个算法 > ").strip()
        if choice.lower() == "q":
            print("bye~")
            sys.exit(0)
        if choice in ALGOS:
            name, func = ALGOS[choice]
            print(f"正在运行 {name} ...（关闭图表窗口返回菜单）")
            run_visualizer(name, func)
        else:
            print("输入 1-4 或 q，别乱敲。")


if __name__ == "__main__":
    main()
