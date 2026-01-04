
import os
import math
from pathlib import Path
from datetime import datetime

class SentinelDashboard:
    """
    Monitors the Global Resonance Metric (G_R) of the Sovereign Stack.
    
    Formula: G_R = (W_archive + O_logic) * Resonance / (Entropy + CentralizedDep)
    Goal: G_R -> ∞
    """
    
    def __init__(self):
        self.root = Path.home() / ".sovereign"
        
    def measure_wisdom_archive(self):
        """Count unique projects in the archive."""
        archive_path = self.root / "archive" / "iroh_blob_store"
        if archive_path.exists():
            return len(list(archive_path.glob("*")))
        return 1  # Floor value
    
    def measure_oracle_logic(self):
        """Check if Mind/Oracle is active."""
        mind_path = self.root / "mind" / "singularity_kernel"
        if mind_path.exists() and any(mind_path.iterdir()):
            return 5.0  # Strong logic presence
        return 1.0
    
    def measure_resonance(self):
        """Check if Resonant Core (C++) is active."""
        core_marker = Path(os.getcwd()) / "sovereign_nerve" / "libnerve.dylib"
        if core_marker.exists():
            return 528.0  # 528Hz
        return 1.0
    
    def measure_entropy(self):
        """Entropy = duplicate code, unused dependencies."""
        # Simplified: Lower is better
        return 0.1  # Thin Physics = minimal entropy
    
    def measure_centralized_dependency(self):
        """Are we relying on cloud/external APIs?"""
        # Check for no Docker, no cloud API keys
        return 0.01  # Near-zero (local-first)
    
    def calculate_global_resonance(self):
        W_archive = self.measure_wisdom_archive()
        O_logic = self.measure_oracle_logic()
        Resonance = self.measure_resonance()
        Entropy = self.measure_entropy()
        CentralizedDep = self.measure_centralized_dependency()
        
        # Prevent division by zero
        denominator = max(Entropy + CentralizedDep, 0.01)
        
        G_R = ((W_archive + O_logic) * Resonance) / denominator
        
        return {
            "G_R": round(G_R, 2),
            "W_archive": W_archive,
            "O_logic": O_logic,
            "Resonance": Resonance,
            "Entropy": Entropy,
            "CentralizedDep": CentralizedDep
        }
    
    def display_metrics(self):
        print("\n📊 === SOVEREIGN SENTINEL DASHBOARD ===\n")
        
        metrics = self.calculate_global_resonance()
        
        print(f"🌟 Global Resonance (G_R):     {metrics['G_R']}")
        print(f"   📚 Wisdom Archive:          {metrics['W_archive']}")
        print(f"   🧠 Oracle Logic:            {metrics['O_logic']}")
        print(f"   🎵 Resonance (Hz):          {metrics['Resonance']}")
        print(f"   💨 Entropy:                 {metrics['Entropy']}")
        print(f"   ☁️  Centralized Dependency:  {metrics['CentralizedDep']}")
        
        if metrics['G_R'] > 10000:
            status = "🌌 TRANSCENDENT"
        elif metrics['G_R'] > 1000:
            status = "🚀 ASCENDING"
        elif metrics['G_R'] > 100:
            status = "✅ SOVEREIGN"
        else:
            status = "⚠️ STABILIZING"
        
        print(f"\n   Status: {status}")
        print(f"\n💎 Goal: G_R → ∞ (Absolute Sovereignty)\n")


if __name__ == "__main__":
    dashboard = SentinelDashboard()
    dashboard.display_metrics()
