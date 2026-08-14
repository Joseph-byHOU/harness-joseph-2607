# Package logger 实现了统一日志记录
import sys
from datetime import datetime
from typing import Any


class Logger:
    """统一日志器"""

    def __init__(self):
        self.info_prefix = "[INFO]"
        self.warn_prefix = "[WARN]"
        self.error_prefix = "[ERROR]"

    def _format_message(self, msg: str, **kwargs: Any) -> str:
        """格式化日志消息"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        formatted = f"{timestamp} {msg}"
        if kwargs:
            formatted += " | " + " ".join([f"{k}={v}" for k, v in kwargs.items()])
        return formatted

    def info(self, msg: str, **kwargs: Any) -> None:
        """记录信息日志"""
        print(f"{self.info_prefix} {self._format_message(msg, **kwargs)}")

    def warn(self, msg: str, **kwargs: Any) -> None:
        """记录警告日志"""
        print(f"{self.warn_prefix} {self._format_message(msg, **kwargs)}")

    def error(self, msg: str, **kwargs: Any) -> None:
        """记录错误日志"""
        print(f"{self.error_prefix} {self._format_message(msg, **kwargs)}", file=sys.stderr)
