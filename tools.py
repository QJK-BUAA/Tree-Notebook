# tools.py
import pandas as pd
import io
import sys
import contextlib
import copy

class ExecutionEnvironment:
    def __init__(self):
        # 初始全局变量
        self.globals = {"pd": pd, "sys": sys}
        
    def execute(self, code, previous_locals=None):
        """
        在给定的上下文中执行代码
        :param code: 要执行的代码字符串
        :param previous_locals: 上一个节点的本地变量字典
        :return: (output_string, updated_locals, error_message)
        """
        # 复制上一状态，模拟状态延续
        current_locals = copy.copy(previous_locals) if previous_locals else {}
        
        output_capture = io.StringIO()
        error_msg = None
        
        try:
            # 捕获 stdout
            with contextlib.redirect_stdout(output_capture):
                exec(code, self.globals, current_locals)
        except Exception as e:
            import traceback
            error_msg = traceback.format_exc()
            
        return output_capture.getvalue(), current_locals, error_msg

def data_probe(local_vars):
    """
    2.3 数据影子探针
    提取内存中所有 DataFrame 的元信息
    """
    shadow = {}
    for var_name, var_value in local_vars.items():
        if isinstance(var_value, pd.DataFrame):
            shadow[var_name] = {
                "rows": var_value.shape[0],
                "cols": var_value.shape[1],
                "columns": list(var_value.columns),
                "dtypes": {k: str(v) for k, v in var_value.dtypes.items()},
                "sample": var_value.head(2).to_dict() # 简单取样
            }
    return shadow