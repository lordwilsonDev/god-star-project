#!/usr/bin/env python3
"""
⚡ AGGRESSIVE RAM LIBERATION

Stops non-essential processes to free maximum RAM.
This is more aggressive than the standard cleanup.
"""

import psutil
import subprocess
from pathlib import Path

try:
    from rich.console import Console
    from rich.table import Table
    console = Console()
except:
    class Console:
        def print(self, *args, **kwargs): print(*args)
    console = Console()


def analyze_memory_hogs():
    """Find processes using the most memory."""
    console.print("\n[bold cyan]🔍 TOP MEMORY CONSUMERS[/bold cyan]\n")
    
    processes = []
    for proc in psutil.process_iter(['pid', 'name', 'memory_info', 'cmdline', 'status']):
        try:
            if not proc.info['memory_info']:
                continue
            mem_mb = proc.info['memory_info'].rss / (1024**2)
            if mem_mb > 50:  # Only show processes using > 50MB
                processes.append({
                    'pid': proc.info['pid'],
                    'name': proc.info['name'],
                    'memory_mb': mem_mb,
                    'cmdline': ' '.join(proc.info['cmdline'][:3]) if proc.info['cmdline'] else '',
                    'status': proc.info['status']
                })
        except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError):
            continue
    
    # Sort by memory usage
    processes.sort(key=lambda x: x['memory_mb'], reverse=True)
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("PID", style="cyan", width=8)
    table.add_column("Process", style="yellow", width=20)
    table.add_column("Memory", justify="right", style="red", width=12)
    table.add_column("Command", style="dim", width=50)
    
    total_mb = 0
    for proc in processes[:25]:  # Top 25
        table.add_row(
            str(proc['pid']),
            proc['name'][:20],
            f"{proc['memory_mb']:.1f} MB",
            proc['cmdline'][:50]
        )
        total_mb += proc['memory_mb']
    
    console.print(table)
    console.print(f"\n[bold]Top 25 processes using: {total_mb:.1f} MB ({total_mb/1024:.2f} GB)[/bold]\n")
    
    return processes


def identify_killable_processes(processes):
    """Identify which processes can be safely stopped."""
    
    # Process names that are CRITICAL - NEVER kill these
    critical = {
        'kernel_task', 'launchd', 'systemd', 'WindowServer', 'loginwindow',
        'Finder', 'Dock', 'SystemUIServer', 'controlcenter', 'NotificationCenter',
        'com.apple.WebKit', 'coreaudiod', 'syslogd', 'configd'
    }
    
    # Processes that are safe to kill
    safe_to_kill = []
    
    # Processes that MIGHT be killable (user decision)
    maybe_kill = []
    
    for proc in processes:
        name_lower = proc['name'].lower()
        
        # Skip critical system processes
        if proc['name'] in critical:
            continue
        
        # Automatically safe to kill:
        if any(x in name_lower for x in ['chrome helper', 'slack helper', 'spotify', 'discord']):
            safe_to_kill.append(proc)
        
        # Python processes (might be important)
        elif 'python' in name_lower:
            if 'pressure_test' in proc['cmdline'].lower():
                safe_to_kill.append({**proc, 'reason': 'Long-running test (3h+)'})
            elif 'sovereign_autogen' in proc['cmdline'].lower():
                maybe_kill.append({**proc, 'reason': 'Duplicate autogen process?'})
        
        # Cargo/Rust processes
        elif 'cargo' in name_lower or 'rust' in name_lower:
            maybe_kill.append({**proc, 'reason': 'Rust build (13h+ old)'})
    
    return safe_to_kill, maybe_kill


def show_recommendations(safe_to_kill, maybe_kill):
    """Show what can be killed."""
    console.print("\n[bold green]✅ SAFE TO KILL (Auto)[/bold green]\n")
    
    if safe_to_kill:
        table = Table(show_header=True, header_style="bold green")
        table.add_column("PID", style="cyan")
        table.add_column("Process", style="yellow")
        table.add_column("Memory", justify="right", style="red")
        table.add_column("Reason", style="dim")
        
        for proc in safe_to_kill:
            table.add_row(
                str(proc['pid']),
                proc['name'],
                f"{proc['memory_mb']:.1f} MB",
                proc.get('reason', 'Background helper')
            )
        
        console.print(table)
        console.print()
    else:
        console.print("[dim]None found.[/dim]\n")
    
    console.print("[bold yellow]⚠️  MAYBE KILL (User Decision)[/bold yellow]\n")
    
    if maybe_kill:
        table = Table(show_header=True, header_style="bold yellow")
        table.add_column("PID", style="cyan")
        table.add_column("Process", style="yellow")
        table.add_column("Memory", justify="right", style="red")
        table.add_column("Reason", style="dim")
        
        for proc in maybe_kill:
            table.add_row(
                str(proc['pid']),
                proc['name'],
                f"{proc['memory_mb']:.1f} MB",
                proc.get('reason', 'Unknown')
            )
        
        console.print(table)
        console.print()
    else:
        console.print("[dim]None found.[/dim]\n")


def kill_processes(pids):
    """Terminate processes by PID."""
    freed_mb = 0
    
    for pid in pids:
        try:
            proc = psutil.Process(pid)
            mem_mb = proc.memory_info().rss / (1024**2)
            proc.terminate()
            console.print(f"[green]✓ Killed PID {pid} (freed {mem_mb:.1f} MB)[/green]")
            freed_mb += mem_mb
        except (psutil.NoSuchProcess, psutil.AccessDenied) as e:
            console.print(f"[red]✗ Could not kill PID {pid}: {e}[/red]")
    
    return freed_mb


def main():
    console.print("""
[bold red]
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║         ⚡ AGGRESSIVE RAM LIBERATION ⚡                   ║
║                                                           ║
║         Stop Background Hogs for God Star                ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
[/bold red]
    """)
    
    # Analyze
    processes = analyze_memory_hogs()
    safe_to_kill, maybe_kill = identify_killable_processes(processes)
    
    # Show recommendations
    show_recommendations(safe_to_kill, maybe_kill)
    
    # Calculate potential
    safe_mb = sum(p['memory_mb'] for p in safe_to_kill)
    maybe_mb = sum(p['memory_mb'] for p in maybe_kill)
    
    console.print(f"[bold]Potential RAM recovery:[/bold]")
    console.print(f"  • Safe kills: {safe_mb:.0f} MB ({safe_mb/1024:.2f} GB)")
    console.print(f"  • Maybe kills: {maybe_mb:.0f} MB ({maybe_mb/1024:.2f} GB)")
    console.print(f"  • [green]Total possible: {(safe_mb + maybe_mb)/1024:.2f} GB[/green]\n")
    
    # Ask for permission
    if safe_to_kill or maybe_kill:
        console.print("[bold]Kill safe processes automatically? (y/n):[/bold] ", end="")
        response = input().strip().lower()
        
        if response == 'y':
            console.print()
            safe_pids = [p['pid'] for p in safe_to_kill]
            freed_mb = kill_processes(safe_pids)
            
            console.print(f"\n[bold green]✅ Freed {freed_mb:.0f} MB ({freed_mb/1024:.2f} GB)[/bold green]\n")
            
            # Show updated status
            mem = psutil.virtual_memory()
            console.print(f"[bold]Updated RAM Status:[/bold]")
            console.print(f"  Available: {mem.available / (1024**3):.2f} GB ({100 - mem.percent:.1f}%)\n")
    else:
        console.print("[green]No killable processes found. System is already optimized.[/green]\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]Cancelled.[/yellow]")
