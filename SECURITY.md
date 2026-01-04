# Security Policy

## Reporting a Security Issue

If you discover a security vulnerability in the God Star Project, please report it by:

1. **Email**: Send details to [your-email@example.com]
2. **Do NOT** open a public issue
3. Include:
   - Description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

We will respond within 48 hours and work with you to address the issue.

---

## Security Guarantees

### Sovereignty Constraints

The God Star Project is designed with **sovereignty-first** principles:

- ✅ **100% Local Execution**: All processing happens on your Mac Mini, no cloud APIs
- ✅ **Zero External Dependencies**: No telemetry, analytics, or external services
- ✅ **Atmospheric Shield**: Built-in code veto for cloud imports (see `AtmosphericShield.py`)

### What Files Are Written

The system writes to the following locations:

| Location | Purpose | Sensitivity |
|----------|---------|-------------|
| `.sovereign/archive/` | Iroh blob store for persistent state | Medium (local data) |
| `.sovereign/state/` | Component state files (JSON) | Low (runtime state) |
| `.sovereign/logs/` | System logs | Low (diagnostic data) |
| `/tmp/god_star_*` | Temporary swap files | Low (ephemeral) |

**None of these files are transmitted externally.**

### What Processes Are Spawned

1. **C++ Resonance Kernel** (`libresonance.dylib`)
   - FFI-loaded shared library
   - Generates 528Hz audio tones
   - No network access, pure computation

2. **Iroh P2P Node** (optional, Hive Mind)
   - Local P2P mesh networking
   - Only connects to peer IDs you explicitly configure
   - Uses QUIC protocol for encrypted transport
   - **Status**: Optional, disabled by default

3. **Dashboard Web Server** (`aiohttp`)
   - Binds to `localhost:8765` only
   - No external network exposure
   - Serves local web UI

### What Networking Is Used

| Component | Protocol | Scope | Status |
|-----------|----------|-------|--------|
| Dashboard | HTTP | `localhost:8765` only | Active |
| Hive Mind | QUIC (Iroh) | P2P mesh (opt-in) | Optional |
| Resonance | None | Pure local | Active |

**No external API calls, no telemetry, no cloud services.**

---

## Threat Model Summary

For detailed threat analysis, see [docs/THREAT_MODEL.md](docs/THREAT_MODEL.md).

### Attack Surface

1. **Local Dashboard** (HTTP on localhost)
   - Risk: Low (localhost only, no authentication needed for local use)
   - Mitigation: Bind to 127.0.0.1, not 0.0.0.0

2. **C++ FFI Interface**
   - Risk: Medium (memory safety in FFI boundary)
   - Mitigation: Careful ctypes usage, input validation

3. **Iroh P2P Mesh** (if enabled)
   - Risk: Medium (network exposure to mesh peers)
   - Mitigation: Only connect to trusted peer IDs, encrypted QUIC transport

4. **File System Access**
   - Risk: Low (writes only to `.sovereign/` directory)
   - Mitigation: No privileged file writes, sandboxed to project directory

### Trust Boundaries

```
┌─────────────────────────────────────┐
│  User (trusted)                     │
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│  God Star Python Layer (trusted)    │
│  - Atmospheric Shield enforces      │
│  - CLI, Dashboard, Orchestrator     │
└─────────────────┬───────────────────┘
                  │
┌─────────────────▼───────────────────┐
│  C++ Resonance Kernel (trusted)     │
│  - FFI boundary (validate inputs)   │
└─────────────────────────────────────┘

┌─────────────────────────────────────┐
│  Optional: Iroh P2P Mesh            │
│  (semi-trusted peers)               │
│  - Encrypted, authenticated         │
└─────────────────────────────────────┘
```

---

## Planned Security Features

- [ ] Merkle tree signing for state integrity (in progress)
- [ ] Zero-knowledge heartbeat for liveness proofs
- [ ] Encrypted state at rest (AES-256)
- [ ] Audit log for all state modifications
- [ ] Sandboxed execution environment (macOS sandbox)

---

## Known Limitations

1. **No Authentication**: Dashboard has no auth (assumes trusted local environment)
2. **Limited Input Validation**: FFI interface needs hardening
3. **No Rate Limiting**: Dashboard endpoints are not rate-limited

**These are acceptable for local-only use but would need addressing for multi-user scenarios.**

---

## Compliance

- **GDPR**: Not applicable (no user data collection)
- **Data Residency**: 100% local, no cross-border data transfer
- **Privacy**: No telemetry, analytics, or tracking

---

Last Updated: 2026-01-04
