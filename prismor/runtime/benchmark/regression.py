"""
Regression detector for benchmark results.
"""

import json
from typing import List, Dict, Any, Optional
from dataclasses import dataclass

from .storage import BenchmarkStorage, get_storage, BenchmarkResult
from . import BENCHMARK_CATEGORIES, DEFAULT_THRESHOLD_PCT


@dataclass
class RegressionAlert:
    """A detected regression."""
    category: str
    name: str
    baseline_value: float
    current_value: float
    regression_pct: float
    threshold_pct: float
    commit_hash: str
    branch: str
    detected_at: float
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "category": self.category,
            "name": self.name,
            "baseline_value": self.baseline_value,
            "current_value": self.current_value,
            "regression_pct": self.regression_pct,
            "threshold_pct": self.threshold_pct,
            "commit_hash": self.commit_hash,
            "branch": self.branch,
            "detected_at": self.detected_at
        }


class RegressionDetector:
    """Detects performance regressions in benchmark results."""
    
    def __init__(self, storage: Optional[BenchmarkStorage] = None, 
                 threshold_pct: float = DEFAULT_THRESHOLD_PCT):
        self.storage = storage or get_storage()
        self.threshold_pct = threshold_pct
    
    def check_regressions(self, commit_hash: str = "", branch: str = "") -> List[RegressionAlert]:
        """Check for regressions against baselines."""
        alerts = []
        baselines = self.storage.get_all_baselines(branch)
        
        for baseline in baselines:
            category = baseline["category"]
            name = baseline["name"]
            baseline_value = baseline["baseline_value"]
            
            # Get latest result for this benchmark
            latest_results = self.storage.get_results(
                category=category, name=name, branch=branch, limit=1
            )
            
            if not latest_results:
                continue
            
            latest = latest_results[0]
            current_value = latest.value
            
            # Calculate regression percentage
            if baseline_value > 0:
                # For latency benchmarks, higher is worse
                regression_pct = ((current_value - baseline_value) / baseline_value) * 100
            else:
                regression_pct = 0
            
            # Check if regression exceeds threshold
            if regression_pct > self.threshold_pct:
                alert = RegressionAlert(
                    category=category,
                    name=name,
                    baseline_value=baseline_value,
                    current_value=current_value,
                    regression_pct=regression_pct,
                    threshold_pct=self.threshold_pct,
                    commit_hash=commit_hash or latest.commit_hash,
                    branch=branch or latest.branch,
                    detected_at=time.time()
                )
                alerts.append(alert)
                self.storage.save_regression_alert(alert.to_dict())
        
        return alerts
    
    def check_specific(self, category: str, name: str, current_value: float,
                       commit_hash: str = "", branch: str = "") -> Optional[RegressionAlert]:
        """Check a specific benchmark for regression."""
        baseline = self.storage.get_baseline(category, name, branch)
        if not baseline:
            return None
        
        baseline_value = baseline["baseline_value"]
        
        if baseline_value > 0:
            regression_pct = ((current_value - baseline_value) / baseline_value) * 100
        else:
            regression_pct = 0
        
        if regression_pct > self.threshold_pct:
            alert = RegressionAlert(
                category=category,
                name=name,
                baseline_value=baseline_value,
                current_value=current_value,
                regression_pct=regression_pct,
                threshold_pct=self.threshold_pct,
                commit_hash=commit_hash,
                branch=branch,
                detected_at=time.time()
            )
            self.storage.save_regression_alert(alert.to_dict())
            return alert
        
        return None
    
    def get_trend_analysis(self, category: str, name: str, 
                          branch: Optional[str] = None, days: int = 30) -> Dict[str, Any]:
        """Analyze trend for a benchmark."""
        trend_data = self.storage.get_trend_data(category, name, branch, days)
        
        if len(trend_data) < 2:
            return {"status": "insufficient_data", "points": len(trend_data)}
        
        values = [point["value"] for point in trend_data]
        timestamps = [point["timestamp"] for point in trend_data]
        
        # Simple linear trend
        n = len(values)
        x_mean = sum(range(n)) / n
        y_mean = sum(values) / n
        
        numerator = sum((i - x_mean) * (v - y_mean) for i, v in enumerate(values))
        denominator = sum((i - x_mean) ** 2 for i in range(n))
        
        slope = numerator / denominator if denominator != 0 else 0
        
        # Determine trend direction
        if slope > 0.01:
            trend = "increasing"  # Getting worse for latency
        elif slope < -0.01:
            trend = "decreasing"  # Getting better for latency
        else:
            trend = "stable"
        
        # Calculate volatility
        mean_val = sum(values) / n
        variance = sum((v - mean_val) ** 2 for v in values) / n
        std_dev = variance ** 0.5
        cv = (std_dev / mean_val * 100) if mean_val > 0 else 0
        
        return {
            "status": "ok",
            "trend": trend,
            "slope": slope,
            "mean": mean_val,
            "std_dev": std_dev,
            "coefficient_of_variation_pct": cv,
            "points": n,
            "min": min(values),
            "max": max(values),
            "latest": values[-1],
            "data": trend_data
        }
    
    def generate_report(self, branch: str = "", threshold_pct: Optional[float] = None) -> Dict[str, Any]:
        """Generate a comprehensive regression report."""
        threshold = threshold_pct or self.threshold_pct
        alerts = self.storage.get_regression_alerts(branch=branch, acknowledged=False)
        baselines = self.storage.get_all_baselines(branch)
        
        # Check all baselines for current status
        current_alerts = []
        for baseline in baselines:
            category = baseline["category"]
            name = baseline["name"]
            latest_results = self.storage.get_results(
                category=category, name=name, branch=branch, limit=1
            )
            
            if latest_results:
                latest = latest_results[0]
                baseline_value = baseline["baseline_value"]
                current_value = latest.value
                
                if baseline_value > 0:
                    regression_pct = ((current_value - baseline_value) / baseline_value) * 100
                else:
                    regression_pct = 0
                
                status = "regression" if regression_pct > threshold else "ok"
                if regression_pct < -threshold:
                    status = "improvement"
                
                current_alerts.append({
                    "category": category,
                    "name": name,
                    "baseline_value": baseline_value,
                    "current_value": current_value,
                    "regression_pct": regression_pct,
                    "threshold_pct": threshold,
                    "status": status,
                    "unit": latest.unit
                })
        
        # Summary
        regressions = [a for a in current_alerts if a["status"] == "regression"]
        improvements = [a for a in current_alerts if a["status"] == "improvement"]
        ok = [a for a in current_alerts if a["status"] == "ok"]
        
        return {
            "summary": {
                "total_benchmarks": len(current_alerts),
                "regressions": len(regressions),
                "improvements": len(improvements),
                "stable": len(ok),
                "threshold_pct": threshold
            },
            "regressions": regressions,
            "improvements": improvements,
            "stable": ok,
            "historical_alerts": alerts[:20],  # Last 20 alerts
            "generated_at": time.time()
        }


import time

def get_detector(storage: Optional[BenchmarkStorage] = None, 
                 threshold_pct: float = DEFAULT_THRESHOLD_PCT) -> RegressionDetector:
    """Get or create default detector instance."""
    return RegressionDetector(storage, threshold_pct)