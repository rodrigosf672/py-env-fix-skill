# Python Environment Doctor (`/py-env-fix`) - Claude Code Skill

**One command to diagnose and fix Python environment issues**

Powered by [conda-lens](https://github.com/rodrigosf672/conda-lens) - 13 diagnostic rules covering 60+ real-world scenarios.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

---

## What It Does

The `/py-env-fix` skill transforms cryptic Python environment errors into conversational, actionable fixes.

### Before (Manual Debugging)
```
❌ ImportError: No module named pandas
❌ Version conflict: requires numpy<1.20 but installed 1.26
❌ CUDA version mismatch
❌ "Works on my machine" but fails in CI
```
Time spent: **Hours of frustration**

### After (With `/py-env-fix`)
```
/py-env-fix

✅ "I found the problem! pandas was removed when you updated numpy..."
✅ Shows 2-3 fix options with pros/cons
✅ Executes the fix you choose
✅ Validates it worked
```
Time spent: **30 seconds**

---

## Quick Start

### Installation

1. **Install conda-lens** (one-time setup):
   ```bash
   pip install conda-lens
   ```

2. **Add skill to Claude Code**:
   - Copy `py-env-fix-skill.md` to your Claude Code skills directory
   - Copy `py_env_fix_skill.py` to the same location

3. **Use the skill**:
   ```bash
   # In Claude Code, just type:
   /py-env-fix
   ```

The skill will auto-install conda-lens if it's missing.

---

## Features

### 🚀 Zero-Config Installation
- Auto-installs conda-lens if missing
- Works immediately, no setup needed

### 🧠 Intelligent Context Awareness
Automatically analyzes:
- Error messages in your conversation
- `requirements.txt` or `environment.yml` files
- Python import statements in your code
- CI/CD logs and test failures

### 💬 Conversational Diagnosis
Transforms technical jargon into plain English:

**Technical Output:**
```
Found 9 version conflicts:
traitlets (5.14.3) requires pytest <8.2,>=7.0, but installed: 9.0.2
```

**Conversational Explanation:**
```
I found the problem! Your Jupyter environment has conflicting packages:

Problem:
- IPython updated pytest to 9.0.2
- But traitlets needs pytest <8.2

This happens when conda and pip both manage the same package.

Fix options:
1. Let conda handle everything (safest, 2 min)
2. Downgrade pytest temporarily (quick, 10 sec)
3. Upgrade traitlets (modern, may break extensions)

Which would you like?
```

### 🎯 Smart Fix Suggestions
Claude considers:
- Your project type (data science, web dev, ML)
- Risk level (safe vs breaking changes)
- Team impact
- CI/CD compatibility
- Industry best practices

### 🔒 Safe Execution
- Always asks permission before making changes
- Shows exactly what will be executed
- Validates fixes worked
- Easy undo with `/py-env-fix undo`

### 👥 Team Collaboration
- Generate shareable environment snapshots
- Compare environments with teammates
- Create CI-compatible configurations
- Export to Docker/requirements files

---

## Usage

### Basic Commands

```bash
# Full diagnosis with conversational explanations
/py-env-fix

# Quick 5-second health check
/py-env-fix --quick

# Interactive fixing
/py-env-fix --fix

# Check specific issues
/py-env-fix imports      # Missing imports
/py-env-fix conflicts    # Version conflicts
/py-env-fix cuda         # GPU issues

# Team collaboration
/py-env-fix snapshot     # Share environment
/py-env-fix ci-check     # Pre-deployment validation
```

### Natural Language

You can also just describe your problem:

- "ImportError: No module named pandas"
- "My code works locally but fails in CI"
- "After upgrading PyTorch, everything broke"
- "Is my environment ready for production?"

Claude will automatically invoke the skill and help you fix it.

---

## What It Detects (13 Diagnostic Rules)

Powered by conda-lens's comprehensive diagnostics:

1. **Version Conflicts** - Package A needs version X, but version Y is installed
2. **Duplicate Packages** - Same package installed by pip AND conda
3. **Missing Dependencies** - Required packages not installed
4. **Python Incompatibility** - Package doesn't support your Python version
5. **Platform Mismatches** - Wrong architecture (ARM vs x86)
6. **CUDA Mismatches** - GPU/CUDA version conflicts
7. **Dependency Cycles** - Circular dependencies
8. **Editable Install Shadows** - `pip install -e` causing conflicts
9. **Corrupt Metadata** - Missing or broken package metadata
10. **Multi-Manager Conflicts** - pip/conda/uv/pixi fighting each other
11. **ABI Issues** - Binary compatibility problems
12. **ML Framework Conflicts** - PyTorch/TensorFlow/JAX version issues
13. **Mixed Environment Issues** - Virtual env + conda + system Python

Covers **60+ real-world scenarios** documented in the conda-lens project.

---

## Example Workflows

### Workflow 1: Import Error
```
User: "ImportError: No module named pandas"

Claude: [Runs /py-env-fix]
        "Found it! pandas was removed when you updated numpy.
        Quick fix: pip install pandas
        Should I run that?"

User: "yes"

Claude: [Installs pandas]
        "✅ Fixed! pandas 2.0.0 installed. Your code should work now."
```

### Workflow 2: CI/CD Mismatch
```
User: "Tests pass locally but fail in GitHub Actions"

Claude: [Runs /py-env-fix ci-check]
        "Found the issue!
        - Local: Python 3.11, numpy 1.26
        - CI: Python 3.9, numpy 1.21

        Your code uses numpy.exceptions (added in 1.24).

        Options:
        1. Upgrade CI to Python 3.11 (recommended)
        2. Pin numpy>=1.24 in requirements.txt
        3. Add compatibility shim

        I recommend Option 1. Want me to create the PR?"
```

### Workflow 3: Environment Setup
```
User: "Starting a new ML project with PyTorch"

Claude: [Runs /py-env-fix scaffold ml-pytorch]
        "✅ Environment ready!
        - Python 3.11.14
        - PyTorch 2.1.0 (CUDA 12.1)
        - NumPy 1.26.0 (compatible)
        - All checks passed!

        Snapshot saved to environment.yml"
```

See [examples/skill_examples.md](examples/skill_examples.md) for more detailed workflows.

---

## Architecture

```
┌─────────────────────────────────────────────────────────────┐
│  User Types: /py-env-fix                                    │
└───────────────────────┬─────────────────────────────────────┘
                        │
┌───────────────────────▼─────────────────────────────────────┐
│  Claude Code Skill                                          │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ 1. Check/Install conda-lens                          │  │
│  │ 2. Run Diagnostics (13 rules)                        │  │
│  │ 3. Parse Results                                     │  │
│  │ 4. Gather Context (code, requirements, logs)         │  │
│  │ 5. Generate Conversational Response                  │  │
│  │ 6. Suggest Fixes (with pros/cons)                    │  │
│  │ 7. Execute Fix (with permission)                     │  │
│  │ 8. Validate Fix Worked                               │  │
│  └──────────────────────────────────────────────────────┘  │
└───────────────────────┬─────────────────────────────────────┘
                        │
┌───────────────────────▼─────────────────────────────────────┐
│  conda-lens (Backend Engine)                                │
│  - 13 diagnostic rules                                      │
│  - 60+ scenario coverage                                    │
│  - Multi-manager support (pip/conda/uv/pixi)                │
│  - Fast caching system                                      │
└─────────────────────────────────────────────────────────────┘
```

---

## Success Metrics

### User Value
- ✅ Solves problems in seconds (vs hours of manual debugging)
- ✅ Plain English explanations (no cryptic errors)
- ✅ Safe suggestions (always asks permission)
- ✅ Educational (teaches best practices)

### Technical Performance
- ⚡ < 5 seconds for full diagnosis
- ⚡ 100% cache hit rate for repeated checks
- ⚡ 13 diagnostic rules covering 60+ scenarios
- ⚡ 81/81 tests passing in conda-lens backend

---

## Time Savings

| Task | Manual Debugging | With /py-env-fix |
|------|-----------------|------------------|
| **Diagnose import error** | 15-30 min (Google, Stack Overflow) | 10 sec |
| **Fix version conflict** | 1-2 hours (trial and error) | 30 sec |
| **Compare envs (local vs CI)** | 30 min (manual inspection) | 15 sec |
| **Create env snapshot** | 10 min (write requirements.txt) | 5 sec |
| **Validate for production** | 1 hour (manual testing) | 20 sec |
| **Explain to teammate** | 15 min (Slack back-and-forth) | Share snapshot |

**Total time saved per week: 3-5 hours** (for active Python developers)

---

## Files

- `py_env_fix_skill.py` - Main skill implementation
- `py-env-fix-skill.md` - Skill definition for Claude Code
- `examples/skill_examples.md` - Real-world usage examples
- `demo_skill.sh` - Interactive demo script

---

## Requirements

- **conda-lens** (auto-installed if missing)
- Python 3.9+ (already present in Python environments)

---

## Contributing

This skill is built on top of [conda-lens](https://github.com/rodrigosf672/conda-lens).

Contributions welcome:
1. Report issues: [GitHub Issues](https://github.com/rodrigosf672/conda-lens/issues)
2. Suggest features: [Discussions](https://github.com/rodrigosf672/conda-lens/discussions)
3. Submit PRs: Follow CONTRIBUTING.md

---

## License

MIT License - See [LICENSE](LICENSE) file

---

## Links

- **GitHub**: https://github.com/rodrigosf672/conda-lens
- **conda-lens CLI**: Full-featured diagnostic tool
- **Web Dashboard**: http://localhost:8888 (when running `conda-lens web`)

---

## Quick Start

```bash
# Install conda-lens
pip install conda-lens

# In Claude Code, just type:
/py-env-fix

# That's it! Claude handles the rest.
```

**Stop debugging. Start building.** 🚀
