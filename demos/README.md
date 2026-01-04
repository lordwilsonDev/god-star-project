# God Star Demos

This directory contains demonstration scripts showcasing different aspects of the God Star Project.

## Available Demos

### Minimal Demo (`minimal_demo.py`)

**Purpose**: 30-second proof that the core C++ FFI works

**What it does**:
- Loads the C++ Resonance Kernel
- Generates a 528Hz tone
- Calculates Global Resonance (G_R)
- Shows system status

**What it does NOT do**:
- Start the dashboard
- Initialize the Hive Mind
- Run the Quantum Planner
- Execute Meta-Programming

**Run it**:
```bash
python demos/minimal_demo.py
```

**Expected output**:
```
🌟 God Star - Minimal Demo
========================================

📦 Loading C++ Resonance Kernel...
✅ Resonance Kernel loaded

🎵 Generating 528Hz Solfeggio tone...
✅ Tone generated (first sample: -0.485796)

📊 Calculating Global Resonance (G_R)...
✅ G_R = 114.00

📋 System Status:
   🧬 Resonance Kernel: ACTIVE
   📊 Dashboard: NOT STARTED (demo mode)
   🐝 Hive Mind: NOT STARTED (demo mode)
   📅 Quantum Foresight: NOT STARTED (demo mode)
   🧠 Meta-Programming: NOT STARTED (demo mode)

========================================
✅ Minimal demo complete!
```

---

## Full System Demos

For complete system demonstrations, see:
- `omega_singularity.py` - Full boot sequence
- `god_star_showcase.py` - Extended showcase (if available)
- `complete_stack_demo.py` - Three-layer stack (C++ → Rust → Python)

---

## Troubleshooting

**Problem**: `libresonance.dylib not found`

**Solution**:
```bash
make compile
# or
clang++ -shared -fPIC -O3 -std=c++17 \
  -o core/libresonance.dylib core/resonance_kernel.cpp
```

**Problem**: `ImportError: ctypes`

**Solution**: ctypes is built into Python, this shouldn't happen. Check your Python installation.

**Problem**: Demo runs but no audio output

**Solution**: The minimal demo doesn't play audio, it just generates samples in memory. For actual audio playback, use the full system.

---

## Creating Your Own Demo

1. Copy `minimal_demo.py` as a template
2. Import only what you need
3. Keep it under 100 lines
4. Add it to this README
5. Submit a PR!

---

Last Updated: 2026-01-04
