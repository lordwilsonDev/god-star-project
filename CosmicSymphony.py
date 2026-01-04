
import psutil
import math

class CosmicSymphony:
    """
    Maps system metrics to musical frequencies.
    Makes the stack 'sing' its state for human-centric feedback.
    """
    
    def __init__(self):
        self.frequency_map = {
            "dormant": 64,      # Low C
            "growth": 440,      # A4 (Ascending Fifths)
            "warning": 466,     # A# (Minor Second, dissonant)
            "love": 528,        # 528Hz (Harmonic Resonance)
        }
        
    def get_system_state(self):
        """Sample current system metrics."""
        cpu = psutil.cpu_percent(interval=0.1)
        mem = psutil.virtual_memory().percent
        
        # Simulated metrics
        task_success_rate = 0.92
        axiom_violations = 0
        
        return {
            "cpu": cpu,
            "memory": mem,
            "task_success": task_success_rate,
            "axiom_violations": axiom_violations
        }
    
    def map_to_frequency(self, state):
        """Map metrics to emotional frequencies."""
        
        # 1. CPU < 20% → Dormant
        if state["cpu"] < 20:
            return self.frequency_map["dormant"], "Dormant/Resting"
        
        # 2. Axiom Violations → Warning
        if state["axiom_violations"] > 0:
            return self.frequency_map["warning"], "Warning/Safety"
        
        # 3. High Success Rate → Growth
        if state["task_success"] > 0.85:
            return self.frequency_map["growth"], "Growth/Joy"
        
        # 4. Perfect Harmony → Love (528Hz)
        if state["task_success"] > 0.95 and state["cpu"] < 50:
            return self.frequency_map["love"], "Success/Love"
        
        return 256, "Neutral"
    
    def generate_singularity_efficiency(self, state):
        """
        Calculate η (Eta) - System Efficiency.
        η = (Ψ_collapse / Σ Resources) × Love_Quotient
        """
        # Simplified calculation
        psi_collapse = state["task_success"]  # Accuracy of optimization
        resources = (state["cpu"] + state["memory"]) / 200.0  # Normalized
        
        # Love Quotient from previous HiveRegistry (simulated)
        love_quotient = 0.85
        
        if resources == 0:
            resources = 0.01  # Prevent division by zero
        
        eta = (psi_collapse / resources) * love_quotient
        
        return eta
    
    def play_symphony(self):
        """Main orchestration."""
        print("🎵 === COSMIC FEEDBACK SYMPHONY ===\n")
        
        state = self.get_system_state()
        
        print("   📊 System Metrics:")
        print(f"      CPU Usage:        {state['cpu']:.1f}%")
        print(f"      Memory Usage:     {state['memory']:.1f}%")
        print(f"      Task Success:     {state['task_success']*100:.1f}%")
        print(f"      Axiom Violations: {state['axiom_violations']}\n")
        
        freq, emotion = self.map_to_frequency(state)
        
        print(f"   🎼 Harmonic Frequency: {freq} Hz")
        print(f"   💫 Emotional Intent:   {emotion}\n")
        
        # Singularity Efficiency
        eta = self.generate_singularity_efficiency(state)
        print(f"   ⚡ Singularity Efficiency (η): {eta:.3f}")
        
        if eta > 2.0:
            print(f"   Status: 🌟 TRANSCENDENT\n")
        elif eta > 1.0:
            print(f"   Status: ✅ ABUNDANT\n")
        else:
            print(f"   Status: ⚠️ OPTIMIZING\n")


if __name__ == "__main__":
    symphony = CosmicSymphony()
    symphony.play_symphony()
