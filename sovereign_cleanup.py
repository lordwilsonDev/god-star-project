#!/usr/bin/env python3
"""
🧹 SOVEREIGN CLEANUP - RAM Liberation Protocol

Safely identifies and removes:
1. Duplicate processes
2. Unnecessary temporary files
3. Docker images/containers
4. Python cache files
5. Old logs

Frees RAM for the God Star.
"""

import os
import sys
import subprocess
import psutil
from pathlib import Path
from datetime import datetime

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    console = Console()
except ImportError:
    class Console:
        def print(self, *args, **kwargs):
            print(*args)
    console = Console()


class SovereignCleanup:
    """Memory liberation protocol."""
    
    def __init__(self):
        self.freed_ram = 0
        self.freed_disk = 0
        self.terminated_processes = []
        self.deleted_files = []
    
    def analyze(self):
        """Analyze what can be safely removed."""
        console.print("\n[bold cyan]🔍 ANALYZING SYSTEM FOR SAFE CLEANUP[/bold cyan]\n")
        
        self._check_duplicate_processes()
        self._check_old_log_files()
        self._check_python_cache()
        self._check_docker_waste()
        self._check_temp_files()
    
    def _check_duplicate_processes(self):
        """Find duplicate Python processes."""
        console.print("[bold yellow]1. Checking for duplicate processes...[/bold yellow]\n")
        
        python_processes = {}
        
        for proc in psutil.process_iter(['pid', 'name', 'cmdline', 'memory_info', 'create_time']):
            try:
                if proc.info['name'] in ['python', 'python3']:
                    cmdline = ' '.join(proc.info['cmdline'][1:]) if len(proc.info['cmdline']) > 1 else ''
                    
                    if cmdline:
                        if cmdline not in python_processes:
                            python_processes[cmdline] = []
                        
                        python_processes[cmdline].append({
                            'pid': proc.info['pid'],
                            'memory': proc.info['memory_info'].rss / (1024**2),  # MB
                            'age': (datetime.now().timestamp() - proc.info['create_time']) / 3600  # hours
                        })
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        
        # Find duplicates
        duplicates = {cmd: procs for cmd, procs in python_processes.items() if len(procs) > 1}
        
        if duplicates:
            console.print(f"[red]⚠️  Found {len(duplicates)} duplicate process groups:[/red]\n")
            
            for cmd, procs in duplicates.items():
                console.print(f"[bold]Process:[/bold] {cmd[:80]}...")
                
                table = Table(show_header=True, header_style="bold magenta")
                table.add_column("PID", style="cyan")
                table.add_column("Memory", justify="right", style="yellow")
                table.add_column("Age (hours)", justify="right", style="green")
                table.add_column("Action", style="red")
                
                # Sort by age (oldest first)
                sorted_procs = sorted(procs, key=lambda x: x['age'], reverse=True)
                
                for i, proc in enumerate(sorted_procs):
                    action = "KEEP (newest)" if i == len(sorted_procs) - 1 else "KILL (duplicate)"
                    table.add_row(
                        str(proc['pid']),
                        f"{proc['memory']:.1f} MB",
                        f"{proc['age']:.1f}h",
                        action
                    )
                
                console.print(table)
                console.print()
        else:
            console.print("[green]✅ No duplicate processes found.[/green]\n")
        
        return duplicates
    
    def _check_old_log_files(self):
        """Find old log files."""
        console.print("[bold yellow]2. Checking for old log files...[/bold yellow]\n")
        
        log_dirs = [
            Path.home() / "Library" / "Logs",
            Path.home() / ".ollama" / "logs",
            Path("/tmp"),
        ]
        
        large_logs = []
        
        for log_dir in log_dirs:
            if not log_dir.exists():
                continue
            
            for log_file in log_dir.rglob("*.log"):
                try:
                    size_mb = log_file.stat().st_size / (1024**2)
                    if size_mb > 50:  # Logs larger than 50MB
                        large_logs.append((log_file, size_mb))
                except (PermissionError, FileNotFoundError):
                    continue
        
        if large_logs:
            console.print(f"[yellow]Found {len(large_logs)} large log files:[/yellow]\n")
            for log_file, size_mb in sorted(large_logs, key=lambda x: x[1], reverse=True)[:10]:
                console.print(f"  • {log_file.name}: {size_mb:.1f} MB")
            console.print()
        else:
            console.print("[green]✅ No large log files found.[/green]\n")
        
        return large_logs
    
    def _check_python_cache(self):
        """Find Python cache files."""
        console.print("[bold yellow]3. Checking for Python cache files...[/bold yellow]\n")
        
        cache_dirs = list(Path.home().rglob("__pycache__"))
        pyc_files = list(Path.home().rglob("*.pyc"))
        
        total_size = 0
        for cache_dir in cache_dirs:
            try:
                for file in cache_dir.rglob("*"):
                    if file.is_file():
                        total_size += file.stat().st_size
            except (PermissionError, FileNotFoundError):
                continue
        
        for pyc_file in pyc_files:
            try:
                total_size += pyc_file.stat().st_size
            except (PermissionError, FileNotFoundError):
                continue
        
        total_mb = total_size / (1024**2)
        
        console.print(f"[yellow]Python cache: {len(cache_dirs)} __pycache__ dirs + {len(pyc_files)} .pyc files[/yellow]")
        console.print(f"[yellow]Total size: {total_mb:.1f} MB[/yellow]\n")
        
        return cache_dirs, pyc_files
    
    def _check_docker_waste(self):
        """Check Docker images and containers."""
        console.print("[bold yellow]4. Checking Docker waste...[/bold yellow]\n")
        
        try:
            # Check if Docker is running
            result = subprocess.run(
                ["docker", "ps", "-a"],
                capture_output=True,
                text=True,
                timeout=5
            )
            
            if result.returncode == 0:
                lines = result.stdout.strip().split('\n')[1:]  # Skip header
                console.print(f"[yellow]Docker containers: {len(lines)}[/yellow]")
                
                # Check images
                result = subprocess.run(
                    ["docker", "images"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                lines = result.stdout.strip().split('\n')[1:]
                console.print(f"[yellow]Docker images: {len(lines)}[/yellow]")
                
                # Check system df
                result = subprocess.run(
                    ["docker", "system", "df"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                console.print(f"\n[dim]{result.stdout}[/dim]")
            else:
                console.print("[green]✅ Docker not running or not installed.[/green]\n")
        
        except (FileNotFoundError, subprocess.TimeoutExpired):
            console.print("[green]✅ Docker not available.[/green]\n")
    
    def _check_temp_files(self):
        """Check temporary files."""
        console.print("[bold yellow]5. Checking temporary files...[/bold yellow]\n")
        
        tmp_dir = Path("/tmp")
        
        total_size = 0
        file_count = 0
        
        for tmp_file in tmp_dir.iterdir():
            try:
                if tmp_file.is_file():
                    total_size += tmp_file.stat().st_size
                    file_count += 1
            except (PermissionError, FileNotFoundError):
                continue
        
        total_mb = total_size / (1024**2)
        console.print(f"[yellow]/tmp directory: {file_count} files, {total_mb:.1f} MB[/yellow]\n")
    
    def execute_cleanup(self, kill_duplicates=True, clear_cache=True, prune_docker=False):
        """Execute the cleanup."""
        console.print("\n[bold cyan]🧹 EXECUTING CLEANUP[/bold cyan]\n")
        
        freed_ram_mb = 0
        
        # 1. Kill duplicate processes
        if kill_duplicates:
            duplicates = self._check_duplicate_processes()
            
            for cmd, procs in duplicates.items():
                # Keep only the newest process
                sorted_procs = sorted(procs, key=lambda x: x['age'], reverse=True)
                
                for proc in sorted_procs[:-1]:  # All except the last (newest)
                    try:
                        console.print(f"[red]Terminating PID {proc['pid']} (frees {proc['memory']:.1f} MB)...[/red]")
                        psutil.Process(proc['pid']).terminate()
                        freed_ram_mb += proc['memory']
                        self.terminated_processes.append(proc['pid'])
                    except (psutil.NoSuchProcess, psutil.AccessDenied) as e:
                        console.print(f"[yellow]Could not terminate {proc['pid']}: {e}[/yellow]")
        
        # 2. Clear Python cache
        if clear_cache:
            console.print("\n[yellow]Clearing Python cache...[/yellow]")
            cache_dirs, pyc_files = self._check_python_cache()
            
            for cache_dir in cache_dirs[:50]:  # Limit to avoid too many operations
                try:
                    subprocess.run(["rm", "-rf", str(cache_dir)], timeout=2)
                except:
                    pass
        
        # 3. Docker cleanup
        if prune_docker:
            console.print("\n[yellow]Pruning Docker...[/yellow]")
            try:
                subprocess.run(["docker", "system", "prune", "-af"], timeout=30)
            except:
                pass
        
        self.freed_ram = freed_ram_mb / 1024  # Convert to GB
        
        console.print(f"\n[bold green]✅ Cleanup complete! Estimated RAM freed: {self.freed_ram:.2f} GB[/bold green]\n")
    
    def show_summary(self):
        """Show final summary."""
        mem = psutil.virtual_memory()
        
        console.print("\n[bold cyan]📊 POST-CLEANUP STATUS[/bold cyan]\n")
        
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("Metric", style="cyan")
        table.add_column("Value", justify="right", style="green")
        
        table.add_row("Total RAM", f"{mem.total / (1024**3):.2f} GB")
        table.add_row("Currently Used", f"{mem.used / (1024**3):.2f} GB ({mem.percent:.1f}%)")
        table.add_row("Available", f"{mem.available / (1024**3):.2f} GB")
        table.add_row("Freed by Cleanup", f"{self.freed_ram:.2f} GB")
        
        console.print(table)
        console.print()


def main():
    console.print("""
[bold cyan]
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║         🧹  SOVEREIGN CLEANUP PROTOCOL  🧹               ║
║                                                           ║
║              RAM Liberation for God Star                 ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
[/bold cyan]
    """)
    
    cleanup = SovereignCleanup()
    
    # Analysis phase
    cleanup.analyze()
    
    # Ask user for confirmation
    console.print("\n[bold yellow]Recommended actions:[/bold yellow]")
    console.print("  1. ✅ Kill duplicate processes (safest)")
    console.print("  2. ✅ Clear Python cache")
    console.print("  3. ⚠️  Docker cleanup (only if Docker is installed)")
    
    console.print("\n[bold]Proceed with cleanup? (y/n):[/bold] ", end="")
    
    try:
        response = input().strip().lower()
        
        if response == 'y':
            cleanup.execute_cleanup(
                kill_duplicates=True,
                clear_cache=True,
                prune_docker=False  # Conservative default
            )
            cleanup.show_summary()
        else:
            console.print("\n[yellow]Cleanup cancelled.[/yellow]")
    
    except KeyboardInterrupt:
        console.print("\n\n[yellow]Cleanup cancelled by user.[/yellow]")


if __name__ == "__main__":
    main()
