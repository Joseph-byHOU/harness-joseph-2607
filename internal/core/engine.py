# Package core 定义了 Harness 统一引擎的核心结构与流程控制
import threading
from typing import Dict, Any, Optional


class Module:
    """所有 Harness 功能模块的统一接口基类"""

    def name(self) -> str:
        """返回模块名称"""
        raise NotImplementedError

    def run(self, ctx: 'Context') -> None:
        """执行模块的核心逻辑"""
        raise NotImplementedError


class Context:
    """统一执行上下文，用于在各模块间传递数据"""

    def __init__(self, config: Dict[str, Any], results: Dict[str, Any], logger):
        self.config = config
        self.results = results
        self.logger = logger


class Engine:
    """统一 Harness 引擎"""

    def __init__(self):
        self.modules: Dict[str, Module] = {}
        self._lock = threading.Lock()

    def register(self, module: Module) -> None:
        """注册功能模块"""
        with self._lock:
            self.modules[module.name()] = module

    def execute(self, ctx: Context, module_names: Optional[list] = None) -> None:
        """按顺序执行指定模块，或执行所有已注册模块"""
        if module_names is None:
            module_names = list(self.modules.keys())

        for name in module_names:
            module = self.modules.get(name)
            if not module:
                raise ValueError(f"Module '{name}' not registered")

            ctx.logger.info(f"Starting module execution", module=name)
            module.run(ctx)
            ctx.logger.info(f"Module execution completed", module=name)
