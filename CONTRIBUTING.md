# Contributing to God Star Project

Thank you for your interest in contributing to the God Star Project! This document provides guidelines for contributing.

## Code of Conduct

- Be respectful and inclusive
- Focus on the Four Axioms: Love, Safety, Abundance, Growth
- No cloud dependencies (sovereignty first)
- Local-first, always

## How to Contribute

### Reporting Issues

1. Check existing issues first
2. Use the issue template (if available)
3. Provide:
   - macOS version
   - Python version
   - Steps to reproduce
   - Expected vs actual behavior

### Submitting Code

1. **Fork the repository**
2. **Create a branch**: `git checkout -b feature/your-feature-name`
3. **Make your changes**
4. **Follow code style** (see below)
5. **Test your changes**: `make test`
6. **Commit**: Use clear, descriptive messages
7. **Push**: `git push origin feature/your-feature-name`
8. **Open a Pull Request**

## Code Style

### Python

- Follow PEP 8
- Use type hints where possible
- Format with `ruff format`
- Lint with `ruff check`

**Example**:
```python
def generate_tone(frequency: float, duration: float) -> list[float]:
    """Generate audio samples at specified frequency."""
    # Implementation
    pass
```

### C++

- C++17 standard
- Use `std::` containers (no raw arrays)
- RAII for resource management
- `extern "C"` for all FFI functions

**Example**:
```cpp
extern "C" {
    double* generate_tone(double frequency, double duration) {
        // Implementation
    }
}
```

### Rust

- Rust 2021 edition
- Use `cargo fmt` for formatting
- Use `cargo clippy` for linting
- `#[no_mangle]` for all FFI functions

## Testing Requirements

- Add tests for all new features
- Ensure existing tests pass: `make test`
- Aim for >80% code coverage (aspirational)

## Documentation

- Update `docs/ARCHITECTURE.md` for new organs
- Add docstrings to all public functions
- Update README.md if adding user-facing features

## Sovereignty Checklist

Before submitting, ensure:

- [ ] No external API calls (except optional P2P mesh)
- [ ] No telemetry or analytics
- [ ] No hardcoded credentials
- [ ] Atmospheric Shield approves all code paths
- [ ] Works 100% offline

## PR Review Process

1. **Automated checks** (CI) must pass
2. **Code review** by maintainer
3. **Testing** on clean Mac Mini install
4. **Merge** to main

## Areas for Contribution

### High Priority

- [ ] Improve FFI memory safety (fuzzing)
- [ ] Add more unit tests
- [ ] Expand organ implementations
- [ ] Optimize RAM usage

### Medium Priority

- [ ] Enhanced dashboard features
- [ ] Better error messages
- [ ] Performance profiling
- [ ] Documentation improvements

### Low Priority (but welcome!)

- [ ] Alternative build systems
- [ ] Additional demos
- [ ] Translations (future)

## Questions?

- Open an issue with the `question` label
- Check existing discussions
- Review `docs/ARCHITECTURE.md` for technical details

---

Thank you for helping build sovereign AI! 🌟
