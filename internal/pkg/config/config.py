# Package config 实现了统一配置解析
import yaml
from typing import Dict, Any


def load_config(path: str) -> Dict[str, Any]:
    """加载并解析配置文件"""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        raise Exception(f"Config file not found: {path}")
    except yaml.YAMLError as e:
        raise Exception(f"Failed to parse config file: {e}")
