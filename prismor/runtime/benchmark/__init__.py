"""
Prismor Benchmark Regression Detection System

Provides benchmark execution, storage, and regression detection with SQLite backend.
Categories: policy_engine, mcp_gateway, semantic_guard, secret_cloaking, sandbox, 
hooks, dashboard, supply_chain, audit, cli_performance
"""

from .storage import BenchmarkStorage, BenchmarkResult, get_storage
from .runner import BenchmarkRunner, get_runner
from .regression import RegressionDetector, get_detector
from .cli import register_benchmark_commands

__all__ = [
    "BenchmarkStorage",
    "BenchmarkResult",
    "get_storage",
    "BenchmarkRunner", 
    "get_runner",
    "RegressionDetector",
    "get_detector",
    "register_benchmark_commands",
]

# Benchmark categories aligned with Prismor capabilities
BENCHMARK_CATEGORIES = [
    "policy_engine",
    "mcp_gateway", 
    "semantic_guard",
    "secret_cloaking",
    "sandbox",
    "hooks",
    "dashboard",
    "supply_chain",
    "audit",
    "cli_performance",
]

DEFAULT_THRESHOLD_PCT = 5.0  # 5% regression threshold