"""
Benchmark storage using SQLite for persistence.
"""

import sqlite3
import json
import os
import time
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Optional, List, Dict, Any
from contextlib import contextmanager


@dataclass
class BenchmarkResult:
    """Single benchmark run result."""
    id: Optional[int] = None
    category: str = ""
    name: str = ""
    value: float = 0.0
    unit: str = "ms"  # ms, ops/sec, MB/s, etc.
    timestamp: float = 0.0
    commit_hash: str = ""
    branch: str = ""
    metadata: str = "{}"  # JSON string for extra data
    
    def __post_init__(self):
        if self.timestamp == 0.0:
            self.timestamp = time.time()
        if isinstance(self.metadata, dict):
            self.metadata = json.dumps(self.metadata)


class BenchmarkStorage:
    """SQLite-based storage for benchmark results with regression tracking."""
    
    def __init__(self, db_path: Optional[str] = None):
        if db_path is None:
            # Default to .prismor/benchmarks.db in user home
            prismor_home = Path.home() / ".prismor"
            prismor_home.mkdir(parents=True, exist_ok=True)
            db_path = str(prismor_home / "benchmarks.db")
        
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        """Initialize database schema."""
        with self._conn() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS benchmark_results (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    name TEXT NOT NULL,
                    value REAL NOT NULL,
                    unit TEXT NOT NULL,
                    timestamp REAL NOT NULL,
                    commit_hash TEXT,
                    branch TEXT,
                    metadata TEXT DEFAULT '{}',
                    UNIQUE(category, name, commit_hash, timestamp)
                )
            """)
            
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_category_name 
                ON benchmark_results(category, name)
            """)
            
            conn.execute("""
                CREATE INDEX IF NOT EXISTS idx_timestamp 
                ON benchmark_results(timestamp)
            """)
            
            conn.execute("""
                CREATE TABLE IF NOT EXISTS benchmark_baselines (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    name TEXT NOT NULL,
                    baseline_value REAL NOT NULL,
                    unit TEXT NOT NULL,
                    commit_hash TEXT NOT NULL,
                    branch TEXT NOT NULL,
                    established_at REAL NOT NULL,
                    UNIQUE(category, name, branch)
                )
            """)
            
            conn.execute("""
                CREATE TABLE IF NOT EXISTS regression_alerts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    category TEXT NOT NULL,
                    name TEXT NOT NULL,
                    baseline_value REAL NOT NULL,
                    current_value REAL NOT NULL,
                    regression_pct REAL NOT NULL,
                    threshold_pct REAL NOT NULL,
                    commit_hash TEXT NOT NULL,
                    branch TEXT NOT NULL,
                    detected_at REAL NOT NULL,
                    acknowledged BOOLEAN DEFAULT FALSE
                )
            """)
            
            conn.commit()
    
    @contextmanager
    def _conn(self):
        """Context manager for database connections."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
        finally:
            conn.close()
    
    def save_result(self, result: BenchmarkResult) -> int:
        """Save a benchmark result."""
        with self._conn() as conn:
            cursor = conn.execute("""
                INSERT OR REPLACE INTO benchmark_results 
                (category, name, value, unit, timestamp, commit_hash, branch, metadata)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                result.category, result.name, result.value, result.unit,
                result.timestamp, result.commit_hash, result.branch, result.metadata
            ))
            conn.commit()
            return cursor.lastrowid or 0
    
    def save_results(self, results: List[BenchmarkResult]) -> List[int]:
        """Save multiple benchmark results."""
        ids = []
        with self._conn() as conn:
            for result in results:
                cursor = conn.execute("""
                    INSERT OR REPLACE INTO benchmark_results 
                    (category, name, value, unit, timestamp, commit_hash, branch, metadata)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    result.category, result.name, result.value, result.unit,
                    result.timestamp, result.commit_hash, result.branch, result.metadata
                ))
                ids.append(cursor.lastrowid)
            conn.commit()
        return ids
    
    def get_results(
        self, 
        category: Optional[str] = None,
        name: Optional[str] = None,
        branch: Optional[str] = None,
        limit: int = 100,
        since: Optional[float] = None
    ) -> List[BenchmarkResult]:
        """Get benchmark results with filtering."""
        query = "SELECT * FROM benchmark_results WHERE 1=1"
        params = []
        
        if category:
            query += " AND category = ?"
            params.append(category)
        if name:
            query += " AND name = ?"
            params.append(name)
        if branch:
            query += " AND branch = ?"
            params.append(branch)
        if since:
            query += " AND timestamp >= ?"
            params.append(since)
        
        query += " ORDER BY timestamp DESC LIMIT ?"
        params.append(limit)
        
        with self._conn() as conn:
            rows = conn.execute(query, params).fetchall()
            return [self._row_to_result(row) for row in rows]
    
    def get_latest_per_category(self, branch: Optional[str] = None) -> Dict[str, BenchmarkResult]:
        """Get latest result for each category/name combination."""
        query = """
            SELECT br1.* FROM benchmark_results br1
            INNER JOIN (
                SELECT category, name, MAX(timestamp) as max_ts
                FROM benchmark_results
                WHERE 1=1
        """
        params = []
        
        if branch:
            query += " AND branch = ?"
            params.append(branch)
        
        query += """
                GROUP BY category, name
            ) br2 ON br1.category = br2.category AND br1.name = br2.name AND br1.timestamp = br2.max_ts
        """
        
        with self._conn() as conn:
            rows = conn.execute(query, params).fetchall()
            return {f"{row['category']}.{row['name']}": self._row_to_result(row) for row in rows}
    
    def set_baseline(self, category: str, name: str, value: float, unit: str, 
                     commit_hash: str, branch: str) -> int:
        """Set or update a baseline for regression detection."""
        with self._conn() as conn:
            cursor = conn.execute("""
                INSERT OR REPLACE INTO benchmark_baselines
                (category, name, baseline_value, unit, commit_hash, branch, established_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (category, name, value, unit, commit_hash, branch, time.time()))
            conn.commit()
            return cursor.lastrowid or 0
    
    def get_baseline(self, category: str, name: str, branch: Optional[str] = None) -> Optional[Dict]:
        """Get baseline for a benchmark."""
        query = "SELECT * FROM benchmark_baselines WHERE category = ? AND name = ?"
        params = [category, name]
        
        if branch:
            query += " AND branch = ?"
            params.append(branch)
        else:
            query += " ORDER BY established_at DESC LIMIT 1"
        
        with self._conn() as conn:
            row = conn.execute(query, params).fetchone()
            return dict(row) if row else None
    
    def get_all_baselines(self, branch: Optional[str] = None) -> List[Dict]:
        """Get all baselines."""
        query = "SELECT * FROM benchmark_baselines"
        params = []
        if branch:
            query += " WHERE branch = ?"
            params.append(branch)
        
        with self._conn() as conn:
            rows = conn.execute(query, params).fetchall()
            return [dict(row) for row in rows]
    
    def save_regression_alert(self, alert: Dict) -> int:
        """Save a regression alert."""
        with self._conn() as conn:
            cursor = conn.execute("""
                INSERT INTO regression_alerts
                (category, name, baseline_value, current_value, regression_pct,
                 threshold_pct, commit_hash, branch, detected_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                alert["category"], alert["name"], alert["baseline_value"],
                alert["current_value"], alert["regression_pct"], alert["threshold_pct"],
                alert["commit_hash"], alert["branch"], alert["detected_at"]
            ))
            conn.commit()
            return cursor.lastrowid or 0
    
    def get_regression_alerts(
        self, 
        branch: Optional[str] = None,
        acknowledged: Optional[bool] = None,
        limit: int = 50
    ) -> List[Dict]:
        """Get regression alerts."""
        query = "SELECT * FROM regression_alerts WHERE 1=1"
        params = []
        
        if branch:
            query += " AND branch = ?"
            params.append(branch)
        if acknowledged is not None:
            query += " AND acknowledged = ?"
            params.append(1 if acknowledged else 0)
        
        query += " ORDER BY detected_at DESC LIMIT ?"
        params.append(limit)
        
        with self._conn() as conn:
            rows = conn.execute(query, params).fetchall()
            return [dict(row) for row in rows]
    
    def acknowledge_alert(self, alert_id: int) -> bool:
        """Mark a regression alert as acknowledged."""
        with self._conn() as conn:
            cursor = conn.execute(
                "UPDATE regression_alerts SET acknowledged = TRUE WHERE id = ?",
                (alert_id,)
            )
            conn.commit()
            return cursor.rowcount > 0
    
    def _row_to_result(self, row: sqlite3.Row) -> BenchmarkResult:
        """Convert database row to BenchmarkResult."""
        return BenchmarkResult(
            id=row["id"],
            category=row["category"],
            name=row["name"],
            value=row["value"],
            unit=row["unit"],
            timestamp=row["timestamp"],
            commit_hash=row["commit_hash"] or "",
            branch=row["branch"] or "",
            metadata=row["metadata"] or "{}"
        )
    
    def get_trend_data(
        self, 
        category: str, 
        name: str, 
        branch: Optional[str] = None,
        days: int = 30
    ) -> List[Dict]:
        """Get trend data for charting."""
        since = time.time() - (days * 86400)
        query = """
            SELECT timestamp, value, commit_hash 
            FROM benchmark_results 
            WHERE category = ? AND name = ? AND timestamp >= ?
        """
        params = [category, name, since]
        
        if branch:
            query += " AND branch = ?"
            params.append(branch)
        
        query += " ORDER BY timestamp ASC"
        
        with self._conn() as conn:
            rows = conn.execute(query, params).fetchall()
            return [dict(row) for row in rows]


# Singleton instance for convenience
_default_storage: Optional[BenchmarkStorage] = None


def get_storage(db_path: Optional[str] = None) -> BenchmarkStorage:
    """Get or create default storage instance."""
    global _default_storage
    if _default_storage is None:
        _default_storage = BenchmarkStorage(db_path)
    return _default_storage