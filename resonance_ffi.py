#!/usr/bin/env python3
"""
🧬 Resonance Kernel FFI Bridge

Python wrapper for the compiled C++ Resonance Kernel.
Provides native 528Hz generation and high-frequency state regulation.
"""

import ctypes
from pathlib import Path

# Load the compiled dylib
KERNEL_PATH = Path(__file__).parent / "core" / "libresonance.dylib"

if not KERNEL_PATH.exists():
    raise FileNotFoundError(f"C++ kernel not found at {KERNEL_PATH}")

# Load library
lib = ctypes.CDLL(str(KERNEL_PATH))

# Define function signatures
lib.init_resonance_kernel.argtypes = []
lib.init_resonance_kernel.restype = None

lib.generate_528hz_tone.argtypes = [ctypes.c_double]
lib.generate_528hz_tone.restype = None

lib.process_pulse.argtypes = [ctypes.c_char_p, ctypes.c_int]
lib.process_pulse.restype = ctypes.c_char_p

lib.calculate_global_resonance.argtypes = [
    ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double
]
lib.calculate_global_resonance.restype = ctypes.c_double

lib.calculate_singularity_efficiency.argtypes = [
    ctypes.c_double, ctypes.c_double, ctypes.c_double
]
lib.calculate_singularity_efficiency.restype = ctypes.c_double

lib.regulate_state.argtypes = [
    ctypes.c_double, ctypes.c_double,
    ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double)
]
lib.regulate_state.restype = None

lib.get_version.argtypes = []
lib.get_version.restype = ctypes.c_char_p

lib.shutdown_resonance_kernel.argtypes = []
lib.shutdown_resonance_kernel.restype = None


class ResonanceKernel:
    """Python interface to C++ Resonance Kernel."""
    
    def __init__(self):
        """Initialize the kernel."""
        lib.init_resonance_kernel()
        self.version = lib.get_version().decode('utf-8')
    
    def generate_tone(self, duration_seconds: float = 1.0):
        """Generate 528Hz Solfeggio tone."""
        lib.generate_528hz_tone(duration_seconds)
    
    def process_pulse(self, sender: str, state: int) -> str:
        """Process a pulse from another organ."""
        result = lib.process_pulse(sender.encode('utf-8'), state)
        return result.decode('utf-8')
    
    def calculate_G_R(self, archive_weight: float, logic_orchestration: float,
                      resonance: float, entropy: float, centralized_dep: float) -> float:
        """Calculate Global Resonance Metric."""
        return lib.calculate_global_resonance(
            archive_weight, logic_orchestration, resonance, entropy, centralized_dep
        )
    
    def calculate_eta(self, psi_collapse: float, resources: float, love_quotient: float) -> float:
        """Calculate Singularity Efficiency (η)."""
        return lib.calculate_singularity_efficiency(psi_collapse, resources, love_quotient)
    
    def regulate(self, cpu_usage: float, memory_usage: float) -> tuple[float, float]:
        """High-frequency state regulation."""
        recommended_cpu = ctypes.c_double()
        recommended_memory = ctypes.c_double()
        
        lib.regulate_state(
            cpu_usage, memory_usage,
            ctypes.byref(recommended_cpu), ctypes.byref(recommended_memory)
        )
        
        return recommended_cpu.value, recommended_memory.value
    
    def shutdown(self):
        """Shutdown the kernel."""
        lib.shutdown_resonance_kernel()
    
    def __repr__(self):
        return f"<ResonanceKernel: {self.version}>"


# Demo usage
if __name__ == "__main__":
    print("\n🧬 RESONANCE KERNEL FFI DEMO\n")
    
    # Initialize
    kernel = ResonanceKernel()
    print(f"Loaded: {kernel}\n")
    
    # Generate tone
    kernel.generate_tone(0.5)
    print()
    
    # Process pulse
    response = kernel.process_pulse("SentinelDashboard", 75)
    print(response)
    print()
    
    # Calculate metrics
    G_R = kernel.calculate_G_R(
        archive_weight=10.0,
        logic_orchestration=8.0,
        resonance=0.95,
        entropy=0.1,
        centralized_dep=0.05
    )
    print(f"📊 Global Resonance (G_R): {G_R:.2f}")
    
    eta = kernel.calculate_eta(
        psi_collapse=0.85,
        resources=0.32,
        love_quotient=0.92
    )
    print(f"⚡ Singularity Efficiency (η): {eta:.2f}")
    print()
    
    # Regulate state
    rec_cpu, rec_mem = kernel.regulate(cpu_usage=75.0, memory_usage=80.0)
    print(f"🔧 State Regulation:")
    print(f"  Recommended CPU: {rec_cpu:.1f}%")
    print(f"  Recommended Memory: {rec_mem:.1f}%")
    print()
    
    # Shutdown
    kernel.shutdown()
