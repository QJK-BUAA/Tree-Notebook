# structure.py
import uuid

class ESGNode:
    def __init__(self, parent=None, code="", strategy_intent=""):
        self.id = str(uuid.uuid4())[:8]
        self.parent = parent
        self.children = []  # 子节点列表
        self.depth = 0 if parent is None else parent.depth + 1
        
        # 2.1 Python 代码
        self.code = code
        self.strategy_intent = strategy_intent # 如果是分叉节点，记录策略意图
        
        # 2.2 运行结果与物理状态 (Execution State)
        self.output = ""       # 打印输出 (stdout)
        self.error = None      # 报错信息
        self.local_env = {}    # 模拟物理状态 (Context)
        
        # 2.3 数据影子 (Data Shadow)
        self.data_shadow = {}
        
        # 2.4 & 2.5 评分
        self.completion_score = 0.0
        self.entropy = 0.0
        self.status_probs = {} # {"Effective": p1, "Ineffective": p2, "Destructive": p3}
        
        # 状态标记
        self.is_pruned = False # 是否被剪枝
        self.is_terminal = False # 是否完成任务

    def add_child(self, child_node):
        self.children.append(child_node)

    def get_history_text(self):
        """递归获取历史代码和输出"""
        history = ""
        curr = self
        path = []
        while curr.parent:
            path.append(curr)
            curr = curr.parent
        
        # 逆序重组 (从根节点到父节点)
        for node in reversed(path):
            history += f"\n# Cell Depth {node.depth}\n{node.code}\n# Output:\n{node.output}\n"
        return history

    def __repr__(self):
        return f"<ESGNode {self.id} | Depth: {self.depth} | Score: {self.completion_score} | Entropy: {self.entropy:.2f}>"