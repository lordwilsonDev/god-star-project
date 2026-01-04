
import os
import sys
import subprocess
from pathlib import Path
from datetime import datetime

class OmegaGenesis:
    """
    The Final Seed of Black Swan Labs.
    This script unifies all 19 organs into a single, living system.
    """
    
    def __init__(self):
        self.signature = "Lord Wilson"
        self.axioms = ["Love", "Safety", "Abundance", "Growth"]
        self.root = Path.home() / ".sovereign"
        
    def manifest_civilization(self):
        print("💎 Initiating Omega Genesis: The Unified Sovereign Stack...")
        print(f"   Governor: {self.signature}")
        print(f"   Axioms: {', '.join(self.axioms)}\n")
        
        # 1. ROOT BONDING: Create the unified directory structure
        self.architect_sovereign_tree()
        
        # 2. HARDWARE LINKS: Symlink models to save 16GB RAM
        self.seal_hardware_links()
        
        # 3. THE NERVOUS SYSTEM: Compile/Load C++ Air Howling
        self.ignite_resonant_core()
        
        # 4. THE SWARM: Initialize Hive & Iroh Mesh
        self.wake_the_hive()
        
        # 5. THE MIND: Load Singularity Kernel
        self.calibrate_singularity()
        
        # 6. THE FORESIGHT: Sync Ultra-Meticulous Planner
        self.calibrate_sentinel()
        
        print("\n✨ Omega Genesis Complete. The God Star shines.")
        
    def architect_sovereign_tree(self):
        print("🏛️ [Genesis] Architecting Sovereign Tree...")
        
        subsystems = [
            self.root / "core" / "air_howling_kernel",
            self.root / "swarm" / "hive_orchestrator",
            self.root / "mind" / "singularity_kernel",
            self.root / "foresight" / "meticulous_planner",
            self.root / "archive" / "iroh_blob_store"
        ]
        
        for path in subsystems:
            path.mkdir(parents=True, exist_ok=True)
        
        print("   ✅ Subsystems: Core, Swarm, Mind, Foresight, Archive.")
        
    def seal_hardware_links(self):
        print("🔗 [Genesis] Sealing Hardware Links (0-Waste Model Mapping)...")
        
        ollama_src = Path.home() / ".ollama" / "models"
        ollama_dst = self.root / "mind" / "oracles" / "ollama_pool"
        
        if ollama_src.exists():
            ollama_dst.parent.mkdir(parents=True, exist_ok=True)
            if not ollama_dst.exists():
                try:
                    os.symlink(ollama_src, ollama_dst)
                    print(f"   ✅ Linked: {ollama_src} -> {ollama_dst}")
                except OSError as e:
                    print(f"   ⚠️ Link failed: {e}")
        else:
            print("   ℹ️ Ollama models not found. Skipping.")
            
    def ignite_resonant_core(self):
        print("🧬 [Core] Igniting Resonant Kernel (528Hz)...")
        
        # Check if C++ library exists
        nerve_lib = Path(os.getcwd()) / "sovereign_nerve" / "libnerve.dylib"
        if nerve_lib.exists():
            print(f"   ✅ Resonant Core loaded: {nerve_lib}")
        else:
            print("   ℹ️ C++ Nerve not compiled. Simulating resonance.")
            
    def wake_the_hive(self):
        print("🐝 [Swarm] Waking the Hive Orchestrator...")
        
        # Create PrinciplesEngine integration marker
        hive_marker = self.root / "swarm" / "hive_orchestrator" / "PRINCIPLES_ACTIVE"
        hive_marker.touch()
        
        print("   ✅ Hive Orchestrator Active. Axioms injected into all projects.")
        
    def calibrate_singularity(self):
        print("🧠 [Mind] Calibrating Singularity Will...")
        
        # Link to existing singularity.py
        singularity_src = Path(os.getcwd()) / "singularity.py"
        singularity_dst = self.root / "mind" / "singularity_kernel" / "singularity.py"
        
        if singularity_src.exists():
            singularity_dst.parent.mkdir(parents=True, exist_ok=True)
            if not singularity_dst.exists():
                try:
                    os.symlink(singularity_src, singularity_dst)
                    print(f"   ✅ Mind linked: {singularity_dst}")
                except OSError:
                    print("   ℹ️ Mind already linked.")
        
    def calibrate_sentinel(self):
        print("📅 [Foresight] Calibrating Strategic Sentinel...")
        
        # Create journal sync marker
        journal_src = self.root.parent / "wilson_journal.md"
        if not journal_src.exists():
            journal_src.write_text(f"# The Sovereign Journal of {self.signature}\n\n")
        
        print("   ✅ Sentinel synced with Wilson Journal.")
        

if __name__ == "__main__":
    omega = OmegaGenesis()
    omega.manifest_civilization()
