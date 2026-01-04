"""
🎯 SOVEREIGN PRODUCTION CONFIGURATION

Smart memory allocation strategy for 16GB Mac Mini.
This configuration defines which components run concurrently.
"""

# Memory allocation tiers (all values in GB)
MEMORY_TIERS = {
    "CORE_STACK": {
        # Always-on components (God Star essentials)
        "python_runtime": 0.05,
        "omega_singularity": 0.03,
        "sentinel_dashboard": 0.02,
        "harmonic_slo": 0.02,
        "synchronicity_engine": 0.05,
        "abundance_regulator": 0.02,
        "quantum_optimizer": 0.10,
        "inverted_illuminator": 0.02,
        "cosmic_symphony": 0.02,
        "meta_programming_engine": 0.05,
        "principles_engine": 0.02,
        "hive_registry": 0.02,
        "cpp_resonance_kernel": 0.01,
        "system_buffers": 0.50,
        # TOTAL: 0.93 GB
    },
    
    "OPTIONAL_SERVICES": {
        # Load on-demand only
        "nodejs_hive": 0.15,  # Only if P2P mesh needed
        "ollama_server": 0.20,  # Only if local inference needed
        # TOTAL: 0.35 GB
    },
    
    "AI_MODELS": {
        # NEVER load concurrently - swap as needed
        "deepseek_v3_q4": 4.50,  # Q4 quantized
        "deepseek_r1_14b": 8.00,  # TOO BIG for 16GB
        "llama3_8b": 5.50,
        "qwen2_7b": 4.50,
        # Load ONE at a time via Abundance Regulator
    }
}


# Recommended production configuration
PRODUCTION_CONFIG = {
    "name": "God Star Production (16GB Mac Mini)",
    "total_ram_gb": 16,
    "reserved_for_system_gb": 2.0,  # macOS needs breathing room
    "available_for_god_star_gb": 14.0,
    
    "default_load": {
        "core_stack": True,  # 0.93 GB
        "optional_services": {
            "nodejs_hive": False,  # Load only if deploying P2P
            "ollama_server": True,  # 0.20 GB - needed for inference
        },
        "ai_model": None,  # Load on-demand via Abundance Regulator
    },
    
    "baseline_usage_gb": 0.93 + 0.20,  # Core + Ollama = 1.13 GB
    "headroom_gb": 14.0 - 1.13,  # 12.87 GB available
    
    "strategies": {
        "model_swapping": True,  # Swap models in/out as needed
        "aggressive_hibernation": True,  # Suspend low-priority processes
        "neural_footnotes": True,  # Store context in Iroh, not RAM
        "sovereign_gold_caching": True,  # Cache computed results
    }
}


# Memory-aware component launcher
class SmartLauncher:
    """Launches only what fits in available RAM."""
    
    def __init__(self):
        import psutil
        self.mem = psutil.virtual_memory()
        self.available_gb = self.mem.available / (1024**3)
    
    def can_load(self, component_name, required_gb):
        """Check if component can fit in available RAM."""
        safety_margin = 1.0  # Keep 1GB free
        return (self.available_gb - required_gb) > safety_margin
    
    def recommend_configuration(self):
        """Recommend which components to load."""
        config = {
            "core_stack": True,  # Always load
            "ollama_server": self.can_load("ollama", 0.20),
            "nodejs_hive": False,  # Load only if needed
            "ai_model": None,
        }
        
        # Check if we have room for a model
        core_usage = 0.93 + (0.20 if config["ollama_server"] else 0)
        model_room = self.available_gb - core_usage - 1.0  # 1GB safety
        
        if model_room >= 4.5:
            config["ai_model"] = "deepseek_v3_q4"
        elif model_room >= 2.0:
            config["ai_model"] = "llama3_8b_q4"  # Smaller quantized version
        
        return config


if __name__ == "__main__":
    launcher = SmartLauncher()
    config = launcher.recommend_configuration()
    
    print(f"💎 SOVEREIGN PRODUCTION CONFIG")
    print(f"Available RAM: {launcher.available_gb:.2f} GB\n")
    print(f"Recommended configuration:")
    for key, value in config.items():
        print(f"  • {key}: {value}")
