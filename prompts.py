# prompts.py

# 基础系统设定
SYSTEM_PROMPT = """
你是一个精通Python和数据科学的智能助手，正在Jupyter Notebook环境中工作。
你的目标是通过编写代码单元格（Cell）来一步步解决用户的问题。
"""

# 代码生成 Prompt (用于常规节点生成)
CODE_GENERATION_PROMPT = """
【角色设定】
你是一个Jupyter Notebook环境下的高级数据科学家。进行新单元格python代码续写

【当前任务信息】
用户需求 (Question): {question}
核心知识点 (Concepts): {concepts}
约束条件 (Constraints): {constraints}
输出格式要求，最后任务完成时，按照要求print信息或者保存信息为csv（有时候有csv路径要求就是要保存为csv） : {format}
当前策略: {level}

【历史上下文】
之前的步骤代码与输出如下：
{history}

【当前数据状态 (Data Shadow)】
内存中主要变量的元数据如下：
{data_shadow}

【负面约束 (已验证不可行的方案)】
{negative_constraints}

【指令】
请编写Jupyter Notebook的**下一个代码单元格 (Next Cell)**。
1.仔细分析历史jupyter和当前数据状态，对历史代码进行续写，已经导入的库不用导入，已经定义的变量不用定义。
2.如果需要输出结果，请使用 print() 展示关键信息。
3.请以markdown代码块形式输出，仅输出python代码，不要包含其他文本说明。
4.！ 如果你观察历史上下文，发现任务已经完成，请直接输出中文【任务已完成】(要按照【输出格式要求】打印出信息)
输出示例：
```python
# 你的代码
```
"""

# 策略分叉 Prompt (用于第2/3层生成多个思路)
STRATEGY_BRANCHING_PROMPT = """
【任务】
当前处于解决问题的关键节点，需要发散思维，制定多种不同的分析策略。

【用户需求】
{question}
【历史执行上下文】
{history_context}
【当前数据状态】
{data_shadow}

【指令】
请严格以 JSON 列表格式输出 2 到 3 个不同的下一步策略。
每个策略包含 "strategy_name" (策略名) 和 "intent" (具体意图描述)。

格式示例：
[
    {{ "strategy_name": "DropMissing", "intent": "检测到'Age'列有缺失值，决定直接删除包含缺失值的行，以保证数据纯净。" }},
    {{ "strategy_name": "FillMean", "intent": "检测到'Age'列有缺失值，决定使用平均值进行填充，以保留更多样本量。" }}
]

请输出 JSON：
"""

# 错误修复 Prompt (原位修复)
FIX_ERROR_PROMPT = """
【错误报告】
上一步生成的代码执行失败。

【历史jupyter信息】
{history}

【错误代码】
{code}

【报错信息 (Traceback)】
{error_msg}

【指令】
请分析报错原因，并结合历史上下文，重新输出修正后的代码。
请以markdown代码块形式输出，仅输出python代码，不要包含其他文本说明。
"""

# 评分与熵值评估 Prompt
EVALUATION_PROMPT = """
【评估任务】
你需要作为“观察者”评估当前代码单元格是否完成任务和其风险。
如果您觉得这个代码块解决了问题，并且按照【用户输出约束条件】输出，就大胆的给出1.0，即大于0.9的评分；
{question}
【用户输出约束条件】
{constraints}
【当前代码】
{code}

【当前代码输出】
{output}

【输出要求】
请以 JSON 格式输出以下指标：
1. "completion_score": (0.0 - 1.0) 任务完成度评分。
2. "status_probs": {{ "Effective": float, "Ineffective": float, "Destructive": float }} 
   (三种状态的概率分布，和必须为1.0)

Effective: 数据变化符合逻辑，向目标靠近。
Ineffective: 操作无意义，或引入了噪声。
Destructive: 逻辑错误，导致关键数据丢失或错误。

JSON 示例：
{{
    "completion_score": 0.8,
    "status_probs": {{ "Effective": 0.7, "Ineffective": 0.2, "Destructive": 0.1 }}
}}
"""