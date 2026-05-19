"""
二叉搜索树可视化
随机插入一批数字，画树结构 + 三种遍历顺序高亮。
"""

import matplotlib.pyplot as plt
import random


class TreeNode:
    __slots__ = ("val", "left", "right")

    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, val):
        if self.root is None:
            self.root = TreeNode(val)
        else:
            self._insert(self.root, val)

    def _insert(self, node, val):
        if val < node.val:
            if node.left:
                self._insert(node.left, val)
            else:
                node.left = TreeNode(val)
        elif val > node.val:
            if node.right:
                self._insert(node.right, val)
            else:
                node.right = TreeNode(val)
        # 相等就忽略

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.val)
            self._inorder(node.right, result)

    def preorder(self):
        result = []
        self._preorder(self.root, result)
        return result

    def _preorder(self, node, result):
        if node:
            result.append(node.val)
            self._preorder(node.left, result)
            self._preorder(node.right, result)

    def postorder(self):
        result = []
        self._postorder(self.root, result)
        return result

    def _postorder(self, node, result):
        if node:
            self._postorder(node.left, result)
            self._postorder(node.right, result)
            result.append(node.val)


def compute_positions(node, depth=0, left_bound=0, right_bound=100, positions=None):
    """递归算每个节点的 (x, y) 坐标，x 用二分法分配"""
    if positions is None:
        positions = {}
    if node is None:
        return positions
    x = (left_bound + right_bound) / 2
    y = -depth
    positions[node.val] = (x, y)
    compute_positions(node.left, depth + 1, left_bound, x, positions)
    compute_positions(node.right, depth + 1, x, right_bound, positions)
    return positions


def draw_tree(bst, highlight_seq=None, title="Binary Search Tree"):
    """画整棵树，可高亮一个遍历序列"""
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.axis("off")

    positions = compute_positions(bst.root)

    # 画边
    def draw_edges(node):
        if node is None:
            return
        x1, y1 = positions[node.val]
        for child in (node.left, node.right):
            if child:
                x2, y2 = positions[child.val]
                ax.plot([x1, x2], [y1, y2], color="#b0aba3", linewidth=1.2, zorder=1)
                draw_edges(child)

    draw_edges(bst.root)

    # 画节点
    highlight_set = set()
    if highlight_seq:
        # 把要展示的序列高亮出来（先标记前几个）
        highlight_set = set(list(highlight_seq)[: len(highlight_seq) // 2 + 1])

    for val, (x, y) in positions.items():
        color = "#e07b5a" if val in highlight_set else "#6b8e6b"
        ax.scatter(x, y, s=320, c=color, zorder=2, edgecolors="white", linewidth=1)
        ax.text(x, y - 0.18, str(val), ha="center", fontsize=8, color="white", fontweight="bold")

    # 图例
    ax.set_title(title, fontsize=13, fontweight="bold", pad=12)
    ax.set_xlim(-5, 105)
    ax.set_ylim(-8, 2)

    plt.tight_layout()
    plt.show()


def main():
    # 随机生成一组不重复的数
    random.seed(42)
    nums = random.sample(range(10, 99), 15)
    print("插入顺序:", nums)

    bst = BST()
    for n in nums:
        bst.insert(n)

    print("中序 (inorder)  :", bst.inorder())
    print("先序 (preorder) :", bst.preorder())
    print("后序 (postorder):", bst.postorder())

    while True:
        print("\n---")
        print("[1] 只看树结构")
        print("[2] 中序高亮")
        print("[3] 先序高亮")
        print("[4] 后序高亮")
        print("[q] 退出")
        c = input("> ").strip()
        if c == "q":
            print("bye~")
            break
        elif c == "1":
            draw_tree(bst, highlight_seq=None, title="BST — 纯结构")
        elif c == "2":
            draw_tree(bst, highlight_seq=bst.inorder(), title="BST — Inorder Traversal")
        elif c == "3":
            draw_tree(bst, highlight_seq=bst.preorder(), title="BST — Preorder Traversal")
        elif c == "4":
            draw_tree(bst, highlight_seq=bst.postorder(), title="BST — Postorder Traversal")
        else:
            print("输 1-4 或 q。")


if __name__ == "__main__":
    main()
