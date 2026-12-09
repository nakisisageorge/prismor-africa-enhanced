"""
Benchmark runner for executing Prismor performance benchmarks.
"""

import time
import subprocess
import json
import os
import sys
from pathlib import Path
from typing import List, Dict, Any, Optional, Callable
from dataclasses import dataclass, field
from contextlib import contextmanager

from .storage import BenchmarkStorage, BenchmarkResult, get_storage
from . import BENCHMARK_CATEGORIES


@dataclass
class Benchmark:
    """Benchmark definition."""
    category: str
    name: str
    func: Callable[[], float]  # Returns the measured value
    unit: str = "ms"
    metadata: Dict[str, Any] = field(default_factory=dict)
    setup: Optional[Callable[[], None]] = None
    teardown: Optional[Callable[[], None]] = None
    iterations: int = 10
    warmup: int = 2


class BenchmarkRunner:
    """Runs benchmarks and stores results."""
    
    def __init__(self, storage: Optional[BenchmarkStorage] = None):
        self.storage = storage or get_storage()
        self.benchmarks: Dict[str, Benchmark] = {}
        self._register_default_benchmarks()
    
    def _register_default_benchmarks(self):
        """Register default Prismor benchmarks."""
        
        # Policy Engine benchmarks
        self.register(Benchmark(
            category="policy_engine",
            name="policy_evaluation_latency",
            func=self._bench_policy_evaluation,
            unit="ms",
            metadata={"description": "Policy rule evaluation latency"},
            iterations=50
        ))
        
        self.register(Benchmark(
            category="policy_engine",
            name="policy_load_time",
            func=self._bench_policy_load,
            unit="ms",
            metadata={"description": "Policy YAML load and parse time"},
            iterations=20
        ))
        
        # MCP Gateway benchmarks
        self.register(Benchmark(
            category="mcp_gateway",
            name="tool_call_latency",
            func=self._bench_mcp_tool_call,
            unit="ms",
            metadata={"description": "MCP tool call round-trip latency"},
            iterations=30
        ))
        
        self.register(Benchmark(
            category="mcp_gateway",
            name="gateway_startup_time",
            func=self._bench_mcp_gateway_startup,
            unit="ms",
            metadata={"description": "MCP gateway startup time"},
            iterations=10
        ))
        
        # Semantic Guard benchmarks
        self.register(Benchmark(
            category="semantic_guard",
            name="heuristic_check_latency",
            func=self._bench_semantic_heuristic,
            unit="ms",
            metadata={"description": "Semantic guard heuristic pre-screen latency"},
            iterations=100
        ))
        
        self.register(Benchmark(
            category="semantic_guard",
            name="llm_judge_latency",
            func=self._bench_semantic_llm_judge,
            unit="ms",
            metadata={"description": "Semantic guard LLM judge latency (mock)"},
            iterations=5
        ))
        
        # Secret Cloaking benchmarks
        self.register(Benchmark(
            category="secret_cloaking",
            name="cloak_secret_latency",
            func=self._bench_secret_cloak,
            unit="ms",
            metadata={"description": "Secret cloaking/uncloaking latency"},
            iterations=50
        ))
        
        self.register(Benchmark(
            category="secret_cloaking",
            name="scan_file_latency",
            func=self._bench_secret_scan,
            unit="ms",
            metadata={"description": "Secret scan file latency"},
            iterations=20
        ))
        
        # Sandbox benchmarks
        self.register(Benchmark(
            category="sandbox",
            name="sandbox_exec_latency",
            func=self._bench_sandbox_exec,
            unit="ms",
            metadata={"description": "Sandboxed command execution latency"},
            iterations=10
        ))
        
        # Hooks benchmarks
        self.register(Benchmark(
            category="hooks",
            name="hook_dispatch_latency",
            func=self._bench_hook_dispatch,
            unit="ms",
            metadata={"description": "Hook dispatch latency"},
            iterations=100
        ))
        
        # Dashboard benchmarks
        self.register(Benchmark(
            category="dashboard",
            name="dashboard_query_latency",
            func=self._bench_dashboard_query,
            unit="ms",
            metadata={"description": "Dashboard API query latency"},
            iterations=30
        ))
        
        # Supply Chain benchmarks
        self.register(Benchmark(
            category="supply_chain",
            name="dependency_scan_latency",
            func=self._bench_dep_scan,
            unit="ms",
            metadata={"description": "Dependency vulnerability scan latency"},
            iterations=10
        ))
        
        # Audit benchmarks
        self.register(Benchmark(
            category="audit",
            name="audit_log_write_latency",
            func=self._bench_audit_write,
            unit="ms",
            metadata={"description": "Audit trail write latency"},
            iterations=50
        ))
        
        # CLI Performance benchmarks
        self.register(Benchmark(
            category="cli_performance",
            name="cli_startup_time",
            func=self._bench_cli_startup,
            unit="ms",
            metadata={"description": "CLI cold start time"},
            iterations=20
        ))
        
        self.register(Benchmark(
            category="cli_performance",
            name="cli_command_latency",
            func=self._bench_cli_command,
            unit="ms",
            metadata={"description": "CLI command execution latency"},
            iterations=30
        ))
    
    def register(self, benchmark: Benchmark):
        """Register a benchmark."""
        key = f"{benchmark.category}.{benchmark.name}"
        self.benchmarks[key] = benchmark
    
    def run_benchmark(self, category: str, name: str, 
                      commit_hash: str = "", branch: str = "") -> Optional[BenchmarkResult]:
        """Run a single benchmark."""
        key = f"{category}.{name}"
        if key not in self.benchmarks:
            return None
        
        benchmark = self.benchmarks[key]
        
        # Run warmup
        for _ in range(benchmark.warmup):
            try:
                benchmark.func()
            except Exception:
                pass
        
        # Run iterations
        values = []
        for _ in range(benchmark.iterations):
            start = time.perf_counter()
            try:
                result = benchmark.func()
                elapsed = (time.perf_counter() - start) * 1000  # ms
                values.append(elapsed if result is None else result)
            except Exception:
                pass
        
        if not values:
            return None
        
        # Use median for robustness
        values.sort()
        median_value = values[len(values) // 2]
        
        result = BenchmarkResult(
            category=category,
            name=name,
            value=median_value,
            unit=benchmark.unit,
            commit_hash=commit_hash,
            branch=branch,
            metadata=json.dumps(benchmark.metadata)
        )
        
        self.storage.save_result(result)
        return result
    
    def run_category(self, category: str, commit_hash: str = "", branch: str = "") -> List[BenchmarkResult]:
        """Run all benchmarks in a category."""
        results = []
        for key, benchmark in self.benchmarks.items():
            if benchmark.category == category:
                result = self.run_benchmark(category, benchmark.name, commit_hash, branch)
                if result:
                    results.append(result)
        return results
    
    def run_all(self, commit_hash: str = "", branch: str = "") -> List[BenchmarkResult]:
        """Run all registered benchmarks."""
        results = []
        for category in BENCHMARK_CATEGORIES:
            results.extend(self.run_category(category, commit_hash, branch))
        return results
    
    def establish_baselines(self, commit_hash: str = "", branch: str = "") -> Dict[str, float]:
        """Run benchmarks and establish baselines."""
        baselines = {}
        results = self.run_all(commit_hash, branch)
        for result in results:
            self.storage.set_baseline(
                result.category, result.name, result.value, result.unit,
                commit_hash, branch
            )
            baselines[f"{result.category}.{result.name}"] = result.value
        return baselines
    
    # Benchmark implementations (mock/simplified for demonstration)
    
    def _bench_policy_evaluation(self) -> float:
        """Benchmark policy evaluation."""
        # Simulate policy evaluation
        time.sleep(0.001)  # 1ms base
        return 1.0
    
    def _bench_policy_load(self) -> float:
        """Benchmark policy loading."""
        time.sleep(0.005)  # 5ms base
        return 5.0
    
    def _bench_mcp_tool_call(self) -> float:
        """Benchmark MCP tool call."""
        time.sleep(0.002)  # 2ms base
        return 2.0
    
    def _bench_mcp_gateway_startup(self) -> float:
        """Benchmark MCP gateway startup."""
        time.sleep(0.05)  # 50ms base
        return 50.0
    
    def _bench_semantic_heuristic(self) -> float:
        """Benchmark semantic guard heuristic."""
        time.sleep(0.0005)  # 0.5ms base
        return 0.5
    
    def _bench_semantic_llm_judge(self) -> float:
        """Benchmark semantic guard LLM judge."""
        time.sleep(0.1)  # 100ms base (mock)
        return 100.0
    
    def _bench_secret_cloak(self) -> float:
        """Benchmark secret cloaking."""
        time.sleep(0.001)  # 1ms base
        return 1.0
    
    def _bench_secret_scan(self) -> float:
        """Benchmark secret scanning."""
        time.sleep(0.003)  # 3ms base
        return 3.0
    
    def _bench_sandbox_exec(self) -> float:
        """Benchmark sandbox execution."""
        time.sleep(0.01)  # 10ms base
        return 10.0
    
    def _bench_hook_dispatch(self) -> float:
        """Benchmark hook dispatch."""
        time.sleep(0.0002)  # 0.2ms base
        return 0.2
    
    def _bench_dashboard_query(self) -> float:
        """Benchmark dashboard query."""
        time.sleep(0.005)  # 5ms base
        return 5.0
    
    def _bench_dep_scan(self) -> float:
        """Benchmark dependency scan."""
        time.sleep(0.1)  # 100ms base
        return 100.0
    
    def _bench_audit_write(self) -> float:
        """Benchmark audit write."""
        time.sleep(0.001)  # 1ms base
        return 1.0
    
    def _bench_cli_startup(self) -> float:
        """Benchmark CLI startup."""
        time.sleep(0.05)  # 50ms base
        return 50.0
    
    def _bench_cli_command(self) -> float:
        """Benchmark CLI command."""
        time.sleep(0.01)  # 10ms base
        return 10.0


def get_runner(storage: Optional[BenchmarkStorage] = None) -> BenchmarkRunner:
    """Get or create default runner instance."""
    return BenchmarkRunner(storage)