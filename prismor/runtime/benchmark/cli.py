"""
CLI commands for benchmark regression detection.
"""

import json
import time
import os
import subprocess
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

from .storage import BenchmarkStorage, get_storage, BenchmarkResult
from .runner import BenchmarkRunner, get_runner
from .regression import RegressionDetector, get_detector
from . import BENCHMARK_CATEGORIES


console = Console()
app = typer.Typer(help="Benchmark regression detection commands")


def _get_git_info() -> tuple[str, str]:
    """Get current git commit hash and branch."""
    try:
        commit_hash = subprocess.run(
            ["git", "rev-parse", "HEAD"], capture_output=True, text=True, check=False
        ).stdout.strip()[:12]
    except Exception:
        commit_hash = "unknown"
    
    try:
        branch = subprocess.run(
            ["git", "rev-parse", "--abbrev-ref", "HEAD"], 
            capture_output=True, text=True, check=False
        ).stdout.strip()
    except Exception:
        branch = "unknown"
    
    return commit_hash, branch


@app.command("run")
def run_benchmarks(
    category: Optional[str] = typer.Option(None, "--category", "-c", help="Run specific category"),
    iterations: int = typer.Option(10, "--iterations", "-n", help="Iterations per benchmark"),
    establish_baseline: bool = typer.Option(False, "--baseline", help="Establish baselines"),
    check_regression: bool = typer.Option(True, "--check/--no-check", help="Check for regressions"),
    threshold: float = typer.Option(5.0, "--threshold", "-t", help="Regression threshold %"),
    output_json: bool = typer.Option(False, "--json", help="Output as JSON"),
):
    """Run benchmarks."""
    commit_hash, branch = _get_git_info()
    
    storage = get_storage()
    runner = get_runner(storage)
    
    # Override iterations if specified
    if iterations != 10:
        for bench in runner.benchmarks.values():
            bench.iterations = iterations
    
    if category:
        if category not in BENCHMARK_CATEGORIES:
            console.print(f"[red]Unknown category: {category}[/red]")
            console.print(f"Available: {', '.join(BENCHMARK_CATEGORIES)}")
            raise typer.Exit(1)
        
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task(f"Running {category} benchmarks...", total=None)
            results = runner.run_category(category, commit_hash, branch)
            progress.update(task, completed=True)
    else:
        with Progress(
            SpinnerColumn(),
            TextColumn("[progress.description]{task.description}"),
            console=console,
        ) as progress:
            task = progress.add_task("Running all benchmarks...", total=None)
            results = runner.run_all(commit_hash, branch)
            progress.update(task, completed=True)
    
    if establish_baseline:
        baselines = runner.establish_baselines(commit_hash, branch)
        console.print(f"[green]Established {len(baselines)} baselines[/green]")
    
    if check_regression:
        detector = get_detector(storage, threshold)
        alerts = detector.check_regressions(commit_hash, branch)
        if alerts:
            console.print(f"[red]⚠ {len(alerts)} regression(s) detected![/red]")
            for alert in alerts:
                console.print(f"  [red]{alert.category}.{alert.name}: {alert.regression_pct:.1f}% regression[/red]")
        else:
            console.print("[green]✓ No regressions detected[/green]")
    
    # Display results
    if output_json:
        data = [
            {
                "category": r.category,
                "name": r.name,
                "value": r.value,
                "unit": r.unit,
                "commit": r.commit_hash,
                "branch": r.branch,
                "timestamp": r.timestamp
            }
            for r in results
        ]
        console.print(json.dumps(data, indent=2))
    else:
        table = Table(title=f"Benchmark Results ({commit_hash[:8]} on {branch})")
        table.add_column("Category", style="cyan")
        table.add_column("Name", style="green")
        table.add_column("Value", justify="right", style="yellow")
        table.add_column("Unit", style="dim")
        
        for result in results:
            table.add_row(result.category, result.name, f"{result.value:.2f}", result.unit)
        
        console.print(table)


@app.command("baseline")
def manage_baselines(
    category: Optional[str] = typer.Option(None, "--category", "-c"),
    name: Optional[str] = typer.Option(None, "--name", "-n"),
    list_baselines: bool = typer.Option(False, "--list", "-l"),
    set_baseline: bool = typer.Option(False, "--set"),
    value: Optional[float] = typer.Option(None, "--value"),
    unit: str = typer.Option("ms", "--unit"),
    show: bool = typer.Option(False, "--show"),
):
    """Manage benchmark baselines."""
    commit_hash, branch = _get_git_info()
    storage = get_storage()
    
    if list_baselines:
        baselines = storage.get_all_baselines(branch)
        if not baselines:
            console.print("[yellow]No baselines set[/yellow]")
            return
        
        table = Table(title=f"Baselines ({branch})")
        table.add_column("Category", style="cyan")
        table.add_column("Name", style="green")
        table.add_column("Baseline", justify="right", style="yellow")
        table.add_column("Unit", style="dim")
        table.add_column("Commit", style="dim")
        
        for b in baselines:
            if category and b["category"] != category:
                continue
            if name and b["name"] != name:
                continue
            table.add_row(b["category"], b["name"], 
                         f"{b['baseline_value']:.2f}", b["unit"], b["commit_hash"][:8])
        
        console.print(table)
    
    elif set_baseline:
        if not category or not name or value is None:
            console.print("[red]--category, --name, and --value required for --set[/red]")
            raise typer.Exit(1)
        
        storage.set_baseline(category, name, value, unit, commit_hash, branch)
        console.print(f"[green]Baseline set: {category}.{name} = {value} {unit}[/green]")
    
    elif show:
        if not category or not name:
            console.print("[red]--category and --name required for --show[/red]")
            raise typer.Exit(1)
        
        baseline = storage.get_baseline(category, name, branch)
        if baseline:
            console.print(json.dumps(baseline, indent=2, default=str))
        else:
            console.print(f"[yellow]No baseline for {category}.{name}[/yellow]")


@app.command("regressions")
def show_regressions(
    branch: Optional[str] = typer.Option(None, "--branch", "-b"),
    acknowledged: bool = typer.Option(False, "--acknowledged", "-a"),
    limit: int = typer.Option(20, "--limit", "-n"),
    output_json: bool = typer.Option(False, "--json"),
):
    """Show regression alerts."""
    storage = get_storage()
    alerts = storage.get_regression_alerts(branch=branch, acknowledged=acknowledged, limit=limit)
    
    if output_json:
        console.print(json.dumps(alerts, indent=2, default=str))
    else:
        if not alerts:
            console.print("[green]No regression alerts[/green]")
            return
        
        table = Table(title="Regression Alerts")
        table.add_column("ID", style="dim")
        table.add_column("Category", style="cyan")
        table.add_column("Name", style="green")
        table.add_column("Baseline", justify="right")
        table.add_column("Current", justify="right", style="yellow")
        table.add_column("Regression %", justify="right", style="red")
        table.add_column("Threshold %", justify="right")
        table.add_column("Commit", style="dim")
        table.add_column("Branch", style="dim")
        table.add_column("Acked", justify="center")
        
        for alert in alerts:
            table.add_row(
                str(alert["id"]),
                alert["category"],
                alert["name"],
                f"{alert['baseline_value']:.2f}",
                f"{alert['current_value']:.2f}",
                f"{alert['regression_pct']:.1f}%",
                f"{alert['threshold_pct']:.1f}%",
                alert["commit_hash"][:8],
                alert["branch"],
                "✓" if alert["acknowledged"] else "✗"
            )
        
        console.print(table)


@app.command("acknowledge")
def acknowledge_regression(
    alert_id: int = typer.Argument(..., help="Alert ID to acknowledge"),
):
    """Acknowledge a regression alert."""
    storage = get_storage()
    if storage.acknowledge_alert(alert_id):
        console.print(f"[green]Alert {alert_id} acknowledged[/green]")
    else:
        console.print(f"[red]Alert {alert_id} not found[/red]")


@app.command("report")
def regression_report(
    branch: Optional[str] = typer.Option(None, "--branch", "-b"),
    threshold: float = typer.Option(5.0, "--threshold", "-t"),
    output_json: bool = typer.Option(False, "--json"),
):
    """Generate comprehensive regression report."""
    storage = get_storage()
    detector = get_detector(storage, threshold)
    report = detector.generate_report(branch=branch or "", threshold_pct=threshold)
    
    if output_json:
        console.print(json.dumps(report, indent=2, default=str))
    else:
        summary = report["summary"]
        console.print(Panel.fit(
            f"[bold]Regression Report[/bold]\n"
            f"Threshold: {summary['threshold_pct']}%\n"
            f"Total: {summary['total_benchmarks']} | "
            f"[red]Regressions: {summary['regressions']}[/red] | "
            f"[green]Improvements: {summary['improvements']}[/green] | "
            f"Stable: {summary['stable']}",
            title="Summary"
        ))
        
        if report["regressions"]:
            table = Table(title="Regressions")
            table.add_column("Category", style="cyan")
            table.add_column("Name", style="green")
            table.add_column("Baseline", justify="right")
            table.add_column("Current", justify="right", style="yellow")
            table.add_column("Regression %", justify="right", style="red")
            table.add_column("Unit", style="dim")
            
            for r in report["regressions"]:
                table.add_row(r["category"], r["name"],
                             f"{r['baseline_value']:.2f}", f"{r['current_value']:.2f}",
                             f"{r['regression_pct']:.1f}%", "ms")
            
            console.print(table)
        
        if report["improvements"]:
            table = Table(title="Improvements")
            table.add_column("Category", style="cyan")
            table.add_column("Name", style="green")
            table.add_column("Baseline", justify="right")
            table.add_column("Current", justify="right", style="green")
            table.add_column("Improvement %", justify="right", style="green")
            table.add_column("Unit", style="dim")
            
            for r in report["improvements"]:
                improvement_pct = abs(r["regression_pct"])
                table.add_row(r["category"], r["name"],
                             f"{r['baseline_value']:.2f}", f"{r['current_value']:.2f}",
                             f"-{improvement_pct:.1f}%", "ms")
            
            console.print(table)


@app.command("trend")
def show_trend(
    category: str = typer.Argument(..., help="Benchmark category"),
    name: str = typer.Argument(..., help="Benchmark name"),
    branch: Optional[str] = typer.Option(None, "--branch", "-b"),
    days: int = typer.Option(30, "--days", "-d"),
    output_json: bool = typer.Option(False, "--json"),
):
    """Show trend analysis for a benchmark."""
    storage = get_storage()
    detector = get_detector(storage)
    analysis = detector.get_trend_analysis(category, name, branch or "", days)
    
    if output_json:
        console.print(json.dumps(analysis, indent=2, default=str))
    else:
        if analysis["status"] == "insufficient_data":
            console.print(f"[yellow]Insufficient data for trend analysis ({analysis['points']} points)[/yellow]")
            return
        
        console.print(Panel.fit(
            f"[bold]Trend Analysis: {category}.{name}[/bold]\n"
            f"Trend: [cyan]{analysis['trend']}[/cyan]\n"
            f"Slope: {analysis['slope']:.4f}\n"
            f"Mean: {analysis['mean']:.2f} ms\n"
            f"Std Dev: {analysis['std_dev']:.2f} ms\n"
            f"CV: {analysis['coefficient_of_variation_pct']:.1f}%\n"
            f"Points: {analysis['points']} (last {days} days)",
            title="Trend Analysis"
        ))


def register_benchmark_commands(main_app: typer.Typer):
    """Register benchmark commands with main CLI app."""
    main_app.add_typer(app, name="benchmark")