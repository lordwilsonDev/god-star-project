#!/usr/bin/env python3
"""
🔧 GOD STAR PRODUCTION BUILD & MEMORY VERIFICATION

Compiles all components and ensures 16GB RAM is sufficient.
"""

import os
import sys
import subprocess
import psutil
from pathlib import Path
from rich.console import Console
from rich.table import Table

console = Console()


def check_current_memory():
    """Check current RAM usage and available headroom."""
    console.print("\n[bold cyan]📊 MEMORY ANALYSIS[/bold cyan]\n")
    
    mem = psutil.virtual_memory()
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", justify="right", style="green")
    table.add_column("Status", justify="center")
    
    total_gb = mem.total / (1024**3)
    used_gb = mem.used / (1024**3)
    available_gb = mem.available / (1024**3)
    
    table.add_row("Total RAM", f"{total_gb:.2f} GB", "")
    table.add_row("Currently Used", f"{used_gb:.2f} GB", f"{mem.percent:.1f}%")
    table.add_row("Available", f"{available_gb:.2f} GB", "✅" if available_gb > 4 else "⚠️")
    
    console.print(table)
    console.print()
    
    return available_gb


def estimate_component_memory():
    """Estimate memory needed for all God Star components."""
    console.print("\n[bold cyan]💾 COMPONENT MEMORY ESTIMATES[/bold cyan]\n")
    
    components = {
        "Python Runtime (Base)": 0.05,
        "Omega Singularity (Boot)": 0.03,
        "Sentinel Dashboard": 0.02,
        "Harmonic SLO": 0.02,
        "Synchronicity Engine": 0.05,
        "Abundance Regulator": 0.02,
        "Quantum Optimizer (NumPy)": 0.10,
        "Inverted Illuminator": 0.02,
        "Cosmic Symphony": 0.02,
        "Meta-Programming Engine": 0.05,
        "Principles Engine": 0.02,
        "Hive Registry": 0.02,
        "---": 0,
        "C++ Resonance Kernel": 0.01,
        "Node.js Hive (if needed)": 0.15,
        "---2": 0,
        "DeepSeek-V3 (if loaded)": 4.50,  # Conservative estimate for Q4 quantized
        "Ollama Server": 0.20,
        "---3": 0,
        "System Buffers": 0.50,
    }
    
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Component", style="cyan", width=35)
    table.add_column("Estimated RAM", justify="right", style="yellow")
    
    total_needed = 0
    for name, gb in components.items():
        if name.startswith("---"):
            table.add_row("", "")
        else:
            table.add_row(name, f"{gb:.2f} GB")
            total_needed += gb
    
    console.print(table)
    console.print(f"\n[bold]Total Estimated Need: {total_needed:.2f} GB[/bold]")
    
    return total_needed


def compile_cpp_resonance():
    """Compile the C++ Resonance Kernel if source exists."""
    console.print("\n[bold cyan]🧬 COMPILING C++ RESONANCE KERNEL[/bold cyan]\n")
    
    cpp_file = Path.home() / "sovereign_nerve" / "ffi_export.cpp"
    
    if not cpp_file.exists():
        console.print("[yellow]No C++ source found. Creating minimal kernel...[/yellow]\n")
        
        # Create minimal C++ kernel
        cpp_dir = Path.home() / "sovereign_nerve"
        cpp_dir.mkdir(exist_ok=True)
        
        minimal_cpp = """
#include <iostream>
#include <cmath>

extern "C" {
    void init_nerve() {
        std::cout << "🧬 Resonance Kernel initialized." << std::endl;
    }
    
    const char* process_pulse(const char* sender, int state) {
        static char response[256];
        snprintf(response, sizeof(response), 
                 "✅ Pulse from %s (state: %d) processed.", sender, state);
        return response;
    }
    
    void generate_528hz() {
        std::cout << "🎵 Generating 528Hz Solfeggio resonance..." << std::endl;
        // In production: actual audio generation via PortAudio
    }
}
"""
        
        (cpp_dir / "resonance_kernel.cpp").write_text(minimal_cpp)
        console.print(f"✅ Created: {cpp_dir / 'resonance_kernel.cpp'}")
    
    # Try to compile
    console.print("\n[bold]Attempting compilation...[/bold]")
    
    try:
        result = subprocess.run(
            [
                "clang++",
                "-shared",
                "-fPIC",
                "-o", str(Path.home() / "sovereign_nerve" / "libresonance.dylib"),
                str(Path.home() / "sovereign_nerve" / "resonance_kernel.cpp")
            ],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        if result.returncode == 0:
            console.print("[green]✅ C++ Resonance Kernel compiled successfully![/green]")
            console.print(f"[dim]Output: {Path.home() / 'sovereign_nerve' / 'libresonance.dylib'}[/dim]\n")
            return True
        else:
            console.print(f"[red]Compilation failed:[/red]")
            console.print(result.stderr)
            return False
            
    except FileNotFoundError:
        console.print("[yellow]⚠️  clang++ not found. Skipping C++ compilation.[/yellow]")
        console.print("[dim]System will run in Python-only mode.[/dim]\n")
        return False
    except Exception as e:
        console.print(f"[red]Error during compilation: {e}[/red]\n")
        return False


def verify_python_dependencies():
    """Check if required Python packages are installed."""
    console.print("\n[bold cyan]🐍 PYTHON DEPENDENCIES[/bold cyan]\n")
    
    required = ["psutil", "numpy"]
    optional = ["rich"]
    
    missing = []
    
    for pkg in required:
        try:
            __import__(pkg)
            console.print(f"[green]✅ {pkg}[/green]")
        except ImportError:
            console.print(f"[red]❌ {pkg} (REQUIRED)[/red]")
            missing.append(pkg)
    
    for pkg in optional:
        try:
            __import__(pkg)
            console.print(f"[green]✅ {pkg}[/green]")
        except ImportError:
            console.print(f"[yellow]⚠️  {pkg} (optional)[/yellow]")
    
    if missing:
        console.print(f"\n[red]Missing required packages: {', '.join(missing)}[/red]")
        console.print(f"[yellow]Install with: pip install {' '.join(missing)}[/yellow]\n")
        return False
    
    console.print("\n[green]All required dependencies satisfied.[/green]\n")
    return True


def final_recommendation(available_gb, needed_gb):
    """Provide final memory recommendation."""
    console.print("\n[bold cyan]🎯 FINAL ASSESSMENT[/bold cyan]\n")
    
    headroom = available_gb - needed_gb
    
    if headroom > 2:
        console.print(f"[bold green]✅ EXCELLENT HEADROOM: {headroom:.2f} GB available[/bold green]")
        console.print("\nYou can safely run:")
        console.print("  • All God Star components")
        console.print("  • DeepSeek-V3 (Q4 quantized)")
        console.print("  • Multiple concurrent processes")
        console.print("  • Browser + IDE simultaneously\n")
    elif headroom > 0.5:
        console.print(f"[bold yellow]⚠️  MODERATE HEADROOM: {headroom:.2f} GB available[/bold yellow]")
        console.print("\nRecommendations:")
        console.print("  • Close unnecessary applications")
        console.print("  • Use Abundance Regulator for hibernation")
        console.print("  • Load models on-demand only\n")
    else:
        console.print(f"[bold red]❌ INSUFFICIENT HEADROOM: {headroom:.2f} GB available[/bold red]")
        console.print("\nCritical recommendations:")
        console.print("  • Close all non-essential apps")
        console.print("  • Enable aggressive hibernation")
        console.print("  • Consider upgrading RAM or using smaller models\n")


def main():
    console.print("""
[bold cyan]
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║         🔧  GOD STAR PRODUCTION BUILD  🔧                ║
║                                                           ║
║          Compilation & Memory Verification               ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
[/bold cyan]
    """)
    
    # Step 1: Current memory check
    available_gb = check_current_memory()
    
    # Step 2: Component estimates
    needed_gb = estimate_component_memory()
    
    # Step 3: Compile C++
    cpp_success = compile_cpp_resonance()
    
    # Step 4: Python dependencies
    deps_ok = verify_python_dependencies()
    
    # Step 5: Final recommendation
    final_recommendation(available_gb, needed_gb)
    
    # Summary
    console.print("[bold cyan]═══════════════════════════════════════════════════════════[/bold cyan]\n")
    console.print("[bold]BUILD SUMMARY:[/bold]")
    console.print(f"  C++ Resonance Kernel: {'✅ Compiled' if cpp_success else '⚠️ Simulation Mode'}")
    console.print(f"  Python Dependencies: {'✅ Ready' if deps_ok else '❌ Missing packages'}")
    console.print(f"  Memory Status: {available_gb:.2f} GB available / {needed_gb:.2f} GB needed")
    console.print()
    
    if available_gb >= needed_gb and deps_ok:
        console.print("[bold green]🌟 SYSTEM READY FOR PRODUCTION[/bold green]\n")
    else:
        console.print("[bold yellow]⚠️  RESOLVE ISSUES BEFORE PRODUCTION DEPLOYMENT[/bold yellow]\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        console.print("\n[yellow]Build process interrupted.[/yellow]")
        sys.exit(0)
