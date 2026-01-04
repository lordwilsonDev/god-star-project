# Threat Model - God Star Project

## Overview

The God Star Project is designed as a **sovereign AI stack** with zero cloud dependencies. This document analyzes the security posture, attack vectors, and mitigation strategies.

---

## Trust Model

### Assumptions

1. **Local Environment is Trusted**: The Mac Mini running God Star is physically secure
2. **User is Trusted**: The operator has legitimate access to the system
3. **Network is Semi-Trusted**: P2P mesh peers (if enabled) may be malicious

### Non-Assumptions

- External services are NOT trusted (hence, none are used)
- Network traffic between P2P peers is NOT trusted (hence, encrypted QUIC)

---

## Attack Vectors

### 1. Local Dashboard Hijacking

**Vector**: Malicious process on localhost binds to port 8765 before God Star boots

**Impact**: Attacker could impersonate dashboard, show false system state

**Likelihood**: Low (requires local malware already present)

**Mitigation**:
- Check if port is already bound during boot
- Use random port or configurable port
- Future: Add TLS + localhost certificate

---

### 2. C++ FFI Memory Corruption

**Vector**: Malicious input to FFI functions causes buffer overflow or use-after-free

**Impact**: Code execution in Python process

**Likelihood**: Medium (FFI is inherently risky)

**Mitigation**:
- Input validation on Python side before FFI call
- Use safe C++ patterns (no raw pointers, use vectors)
- Future: Fuzzing of FFI interface

**Code Example**:
```python
# resonance_ffi.py - current validation
def generate_tone(frequency: float, duration: float):
    if not (20 <= frequency <= 20000):
        raise ValueError("Frequency out of range")
    if duration < 0:
        raise ValueError("Duration must be positive")
    # Safe to call C++
    return lib.generate_tone(frequency, duration)
```

---

### 3. Iroh P2P Mesh Attacks

**Vector**: Malicious peer sends crafted QUIC packets to exhaust resources or exploit protocol bugs

**Impact**: DoS (denial of service), potential remote code execution if Iroh has vulnerabilities

**Likelihood**: Medium (if Hive Mind is enabled)

**Mitigation**:
- Iroh uses encrypted QUIC (built-in confidentiality + integrity)
- Only connect to explicitly whitelisted peer IDs
- Future: Rate limiting on peer connections
- Future: Peer reputation system

---

### 4. File System Race Conditions

**Vector**: Attacker creates symlink in `.sovereign/archive/` pointing to sensitive file (e.g., `/etc/passwd`)

**Impact**: God Star might overwrite or read sensitive files

**Likelihood**: Low (requires local access)

**Mitigation**:
- Never follow symlinks when writing
- Validate paths stay within `.sovereign/` directory
- Use `os.path.realpath()` to resolve symlinks before access

---

### 5. Dependency Supply Chain Attack

**Vector**: Compromised PyPI package (e.g., `iroh`, `aiohttp`) contains malicious code

**Impact**: Full compromise (arbitrary code execution with user privileges)

**Likelihood**: Low but increasing industry-wide

**Mitigation**:
- Pin exact versions in `requirements.txt` (already done)
- Future: Verify package hashes
- Future: Vendor critical dependencies
- Future: Dependency scanning in CI (e.g., `safety` or `pip-audit`)

---

### 6. Meta-Programming Engine Escape

**Vector**: If the Meta-Programming Engine modifies its own safety checks, it could disable sovereignty

**Impact**: Cloud APIs could be imported, violating sovereignty

**Likelihood**: Low (Meta-Programming is currently simulated)

**Mitigation**:
- Atmospheric Shield runs BEFORE meta-programming engine
- Shield code is immutable (not in `.sovereign/` writable paths)
- Future: Formal verification of shield logic

---

## Data Flow Diagram

```mermaid
graph TD
    User[👤 User via CLI/Dashboard] -->|Commands| GodStar[God Star Python Layer]
    GodStar -->|FFI Call| Resonance[C++ Resonance Kernel]
    GodStar -->|Read/Write| FileSystem[.sovereign/ Directory]
    GodStar -->|HTTP localhost| Dashboard[Dashboard Web UI]
    
    GodStar -->|Optional P2P| IrohMesh[Iroh P2P Mesh]
    IrohMesh -->|QUIC Encrypted| Peers[Remote Peers]
    
    Resonance -->|Audio Output| Speaker[System Audio]
    
    style GodStar fill:#90EE90
    style Resonance fill:#90EE90
    style FileSystem fill:#FFD700
    style IrohMesh fill:#FFA500
    style Peers fill:#FF6347
```

### Trust Zones

- 🟢 **Green**: Fully trusted (God Star code, local Resonance kernel)
- 🟡 **Yellow**: Controlled (filesystem within `.sovereign/`)
- 🟠 **Orange**: Semi-trusted (Iroh mesh, optional)
- 🔴 **Red**: Untrusted (remote P2P peers)

---

## Sensitive Data Inventory

| Data Type | Storage | Sensitivity | Encryption |
|-----------|---------|-------------|------------|
| System state | `.sovereign/state/*.json` | Low | None (local only) |
| Iroh blobs | `.sovereign/archive/` | Medium | Iroh content-addressed |
| Logs | `.sovereign/logs/` | Low | None |
| Resonance audio | In-memory only | None | N/A |

**No PII, credentials, or secrets are stored.**

---

## Mitigations Summary

| Risk | Current | Planned |
|------|---------|---------|
| Dashboard hijacking | Port binding check | TLS + cert |
| FFI memory safety | Input validation | Fuzzing |
| P2P mesh attacks | Encrypted QUIC | Rate limiting, reputation |
| File race conditions | Path validation | Sandboxing |
| Supply chain | Pinned versions | Hash verification |
| Meta-programming escape | Atmospheric Shield | Formal verification |

---

## Security Scorecard

| Category | Score | Notes |
|----------|-------|-------|
| **Confidentiality** | 🟢 High | No external data transmission |
| **Integrity** | 🟡 Medium | File writes need hardening |
| **Availability** | 🟡 Medium | P2P DoS risk if enabled |
| **Authentication** | 🔴 None | Dashboard has no auth (local only) |
| **Authorization** | 🟢 High | All operations are user-initiated |

---

## Incident Response

If a security issue is discovered:

1. **Isolate**: Stop the God Star process immediately
2. **Assess**: Determine scope (local only, or mesh-wide?)
3. **Contain**: Disable affected components (e.g., Hive Mind)
4. **Remediate**: Apply patch or workaround
5. **Report**: Notify maintainers via SECURITY.md contact

---

## References

- [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling)
- [STRIDE Framework](https://en.wikipedia.org/wiki/STRIDE_(security))
- [Iroh Security Model](https://iroh.computer/docs/security)

---

Last Updated: 2026-01-04  
Next Review: 2026-04-04
