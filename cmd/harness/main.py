# 统一入口：整合所有模块并提供命令行交互
import os
import sys

# 添加项目根目录到 Python 路径
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
sys.path.insert(0, project_root)

from internal.core.engine import Engine, Context
from internal.modules.pipeline.pipeline import PipelineModule
from internal.modules.test.test import TestModule
from internal.modules.chaos.chaos import ChaosModule
from internal.modules.benchmark.benchmark import BenchmarkModule
from internal.pkg.config.config import load_config
from internal.pkg.logger.logger import Logger


def main():
    print("=== Joseph's Unified Harness ===")

    # 初始化日志
    log = Logger()

    # 加载配置（使用基于脚本位置的绝对路径，确保从任何目录运行都能正确加载）
    config_path = os.path.join(project_root, "configs", "default.yaml")
    try:
        cfg = load_config(config_path)
        log.info("Config loaded successfully", path=config_path)
    except Exception as e:
        log.error("Failed to load config", error=e)
        sys.exit(1)

    # 创建执行上下文
    ctx = Context(
        config={
            "pipeline": cfg.get("pipeline", {}),
            "test": cfg.get("test", {}),
            "chaos": cfg.get("chaos", {}),
            "benchmark": cfg.get("benchmark", {}),
        },
        results={},
        logger=log,
    )

    # 创建引擎并注册所有模块
    engine = Engine()
    engine.register(PipelineModule())
    engine.register(TestModule())
    engine.register(ChaosModule())
    engine.register(BenchmarkModule())

    # 执行所有模块
    try:
        engine.execute(ctx)
    except Exception as e:
        log.error("Harness execution failed", error=e)
        sys.exit(1)

    # 输出执行结果
    print("\n=== Execution Results ===")
    for key, value in ctx.results.items():
        print(f"{key}: {value}")

    print("\n=== Harness execution completed successfully ===")


if __name__ == "__main__":
    main()
