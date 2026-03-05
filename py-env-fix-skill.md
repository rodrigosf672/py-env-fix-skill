# Python Environment Doctor (py-env-fix)

**Powered by conda-lens** - Intelligent Python dependency resolver and environment diagnostics

## Description

The `/py-env-fix` skill helps developers diagnose and fix Python environment issues using conversational AI. It automatically detects import errors, version conflicts, missing dependencies, CUDA mismatches, and multi-manager conflicts, then suggests actionable fixes in plain English.

## Trigger

User types `/py-env-fix` or mentions Python environment issues like:
- "ImportError: No module named X"
- "Version conflict"
- "My code works locally but fails in CI"
- "CUDA version mismatch"
- "Environment is broken"

## What This Skill Does

1. **Auto-installs conda-lens** if not present
2. **Runs comprehensive diagnostics** (13 rules covering 60+ scenarios)
3. **Analyzes context**: reads code, requirements files, error logs
4. **Explains issues** in plain English (not cryptic errors)
5. **Suggests multiple fix options** with pros/cons
6. **Executes fixes** with user approval
7. **Validates** the fix worked

## Skill Behavior

### Step 1: Environment Check
```bash
# Check if conda-lens is installed
which conda-lens || pip install conda-lens
```

### Step 2: Run Diagnostics
```bash
# Full diagnostics
conda-lens diagnose

# Or quick check
conda-lens inspect
```

### Step 3: Parse Results
Parse the diagnostic output and identify:
- **ERROR**: Critical issues (version conflicts, missing deps)
- **WARNING**: Potential problems (duplicates, platform mismatches)
- **INFO**: Advisory information (dependency cycles)

### Step 4: Analyze Context
Check for additional context:
- Recent error messages in the conversation
- `requirements.txt` or `environment.yml` files
- Python files with import statements
- CI/CD logs or test failures

### Step 5: Conversational Response

Transform technical output into conversational format:

**Bad (raw output)**:
```
Found 9 version conflicts:
traitlets (5.14.3) requires pytest <8.2,>=7.0, but installed: 9.0.2
```

**Good (conversational)**:
```
I found the problem! Your Jupyter environment has conflicting packages:

Problem:
- IPython updated pytest to 9.0.2
- But traitlets still needs pytest <8.2

This happens when conda and pip both manage the same package.

Fix options:

Option 1 (Recommended): Let conda handle everything
  $ conda install -c conda-forge traitlets ipython pytest

  Pros: Most reliable, handles dependencies properly
  Cons: Slower than pip

Option 2: Downgrade pytest temporarily
  $ pip install 'pytest<8.2'

  Pros: Quick fix
  Cons: Temporary solution, may break other tools

Option 3: Upgrade traitlets to latest
  $ pip install --upgrade traitlets

  Pros: Modern versions, may fix compatibility
  Cons: Might break Jupyter extensions

Which would you like me to try?
```

### Step 6: Execute Fix (with approval)
```python
# Ask user which option
# Execute chosen command
# Verify the fix worked
conda-lens diagnose  # Re-run to confirm
```

## Command Modes

### Basic Usage
- `/py-env-fix` - Full diagnosis with explanations
- `/py-env-fix --quick` - 5-second health check only
- `/py-env-fix --fix` - Suggest and execute fix interactively

### Specific Problem Types
- `/py-env-fix imports` - Check missing imports in code
- `/py-env-fix conflicts` - Focus on version conflicts only
- `/py-env-fix cuda` - CUDA/GPU diagnostics
- `/py-env-fix migrate` - Plan package manager migration

### Team Collaboration
- `/py-env-fix snapshot` - Generate shareable environment snapshot
- `/py-env-fix ci-check` - Validate for CI/CD deployment

## Example Workflows

### Workflow 1: Import Error
```
User: "ImportError: No module named pandas"