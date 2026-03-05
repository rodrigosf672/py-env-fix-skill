# py-env-fix Skill Examples

Real-world usage examples for the Python Environment Doctor skill.

## Example 1: Import Error

**User Message:**
```
I'm getting "ImportError: No module named pandas" when I run my script
```

**Claude Response:**
```
Let me check your Python environment. Running /py-env-fix...

[Runs conda-lens diagnose]

I found the problem! pandas is not installed in your current environment (conda-lens-dev).

Looking at your project, I see you have a requirements.txt file that includes pandas.

Here's how to fix it:

Option 1 (Recommended): Install from requirements
  $ pip install -r requirements.txt

  This will install pandas and all other dependencies.

Option 2: Install just pandas
  $ pip install pandas

  Quick fix, but you might be missing other packages too.

Would you like me to run Option 1 for you?
```

**User:** yes

**Claude:** [Executes pip install -r requirements.txt]
```
Installing packages...
✅ Successfully installed pandas-2.1.0 and 15 other packages

Let me verify everything works now...
[Re-runs diagnostics]

Perfect! Your environment is now healthy:
- pandas 2.1.0 installed
- All dependencies satisfied
- No conflicts detected

Your code should run now!
```

---

## Example 2: Version Conflict

**User Message:**
```
My tests are failing with some version conflict error
```

**Claude Response:**
```
Let me investigate. Running /py-env-fix...

[Runs conda-lens diagnose]

I found the issue! You have multiple version conflicts:

CRITICAL: pytest version conflict
- Your IPython updated pytest to 9.0.2
- But traitlets (used by Jupyter) requires pytest <8.2

This is a classic conda/pip mixing issue. Both package managers are trying to
manage pytest, causing conflicts.

Here's how to fix it:

Option 1 (Recommended): Standardize on conda
  $ conda install -c conda-forge ipython traitlets pytest

  Pros: Most reliable, handles dependencies automatically
  Cons: Takes longer, ~2 minutes
  Risk: Low

Option 2: Downgrade pytest temporarily
  $ pip install 'pytest<8.2'

  Pros: Quick fix, 10 seconds
  Cons: You'll lose pytest 9.0 features, might break other tools
  Risk: Medium

Option 3: Upgrade traitlets (if available)
  $ pip install --upgrade traitlets

  Pros: Gets you modern versions
  Cons: Might not support pytest 9.0 yet
  Risk: Medium

I recommend Option 1 because it prevents future conflicts. Which would you like?
```

---

## Example 3: CI/CD Mismatch

**User Message:**
```
My tests pass locally but fail in GitHub Actions
```

**Claude Response:**
```
This is a common environment mismatch issue. Let me analyze both environments...

Running /py-env-fix ci-check...

[Compares local env with CI requirements]

Found the issue! Environment differences:

LOCAL:
- Python 3.11.14
- numpy 1.26.0
- pandas 2.1.0

CI (GitHub Actions):
- Python 3.9.13
- numpy 1.21.5
- pandas 1.5.0

Your code uses `pandas.DataFrame.to_markdown()` which was added in pandas 2.0.
This method doesn't exist in pandas 1.5.0 that your CI is using.

Fix options:

Option 1: Update CI to match local (Recommended)
  Update .github/workflows/test.yml:
  ```yaml
  - uses: actions/setup-python@v4
    with:
      python-version: '3.11'
  ```

  Then pin versions in requirements.txt:
  ```
  numpy>=1.26.0
  pandas>=2.1.0
  ```

Option 2: Make code compatible with pandas 1.5
  Replace `df.to_markdown()` with manual formatting

  Pros: Works on older pandas
  Cons: More code, loses nice feature

Option 3: Pin local environment to match CI
  $ pip install pandas==1.5.0 numpy==1.21.5

  Pros: Matches CI exactly
  Cons: You're using older versions

I recommend Option 1 (update CI) because:
- Python 3.11 is faster and has better features
- pandas 2.1 has important bug fixes
- Your team can use modern APIs

Want me to create the PR to update your CI?
```

---

## Example 4: CUDA Mismatch

**User Message:**
```
PyTorch is giving me CUDA errors
```

**Claude Response:**
```
Let me check your GPU setup. Running /py-env-fix cuda...

[Runs CUDA diagnostics]

Found CUDA configuration issues:

YOUR SYSTEM:
- NVIDIA Driver: 525.60.13
- CUDA Capability: 12.0
- GPU: NVIDIA RTX 4090 (24GB)

YOUR PYTORCH:
- PyTorch 2.0.1+cu118
- Compiled for CUDA 11.8
- But your system has CUDA 12.0

PROBLEM: PyTorch is compiled for CUDA 11.8 but your system has CUDA 12.0.
While CUDA 12.0 is backward compatible, the torch+cu118 build can't use CUDA 12.0 features.

Fix options:

Option 1: Install PyTorch with CUDA 12.1 support (Recommended)
  $ pip uninstall torch torchvision torchaudio
  $ pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

  Pros: Matches your system, full performance
  Cons: ~2GB download
  Time: ~5 minutes

Option 2: Keep current PyTorch, works but not optimal
  Your current setup should work (CUDA is backward compatible)
  But you won't get CUDA 12.0 performance improvements

  No action needed if performance is OK.

Option 3: Downgrade NVIDIA driver to 515.x (CUDA 11.8)
  Not recommended - you'd lose CUDA 12.0 features for other apps

I recommend Option 1 to get the best performance from your RTX 4090.
Want me to reinstall PyTorch with CUDA 12.1?
```

---

## Example 5: Quick Health Check

**User Message:**
```
/py-env-fix --quick
```

**Claude Response:**
```
Running quick environment health check...

ENVIRONMENT HEALTH REPORT
================================================================================
Name: ml-project
Python: 3.11.14
Packages: 127

Health Score: 85/100  ⚠️  (Good, but has issues)

SUMMARY:
✅ No critical errors
⚠️  2 warnings detected
ℹ️  1 informational note

WARNINGS:
1. Duplicate packages (2 found)
   - numpy installed by both conda and pip
   - Could cause import confusion

2. Minor version conflicts (1 found)
   - matplotlib needs numpy<2.0, but you have 2.0.1
   - Might work now, but could break

INFO:
- 4 dependency cycles detected (normal for Python)

QUICK RECOMMENDATION:
Run `/py-env-fix --fix` to resolve the 2 warnings.
Estimated fix time: ~30 seconds

Your environment is mostly healthy and should work for development.
Fix before deploying to production.
```

---

## Example 6: Environment Snapshot for Team

**User Message:**
```
/py-env-fix snapshot
```

**Claude Response:**
```
Generating team-shareable environment snapshot...

✅ Snapshot created: environment_snapshot.yaml

SNAPSHOT CONTENTS:
- System info (OS, architecture, Python version)
- All 127 packages with exact versions
- Package managers (pip/conda) for each
- CUDA driver version
- Generated: 2026-03-05 06:15:23 UTC

HOW TO SHARE WITH TEAM:

1. Commit to repo:
   $ git add environment_snapshot.yaml
   $ git commit -m "Add environment snapshot"

2. Team members recreate environment:
   $ conda env create -f environment_snapshot.yaml
   OR
   $ pip install -r <(grep "pip:" environment_snapshot.yaml)

3. View in browser:
   Uploaded to: /Users/you/project/environment_snapshot.yaml

REPRODUCIBILITY GUARANTEE:
This snapshot ensures your entire team uses identical package versions,
eliminating "works on my machine" issues.

Pro tip: Run `/py-env-fix snapshot --git` to automatically commit this file.
```

---

## Example 7: Migration Planning

**User Message:**
```
/py-env-fix migrate
```

**Claude Response:**
```
Let me analyze your package managers...

CURRENT STATE:
- Conda packages: 45 (35%)
- Pip packages: 82 (65%)
- Mixed management detected

This mixing can cause conflicts. Let me plan a migration to standardize.

TARGET OPTIONS:

Option 1: Migrate all to conda (Recommended for data science)
  Pros: Better dependency resolution, handles compiled packages
  Cons: Slower updates, not all packages available
  Feasibility: 92% (8 packages not available in conda)

Option 2: Migrate all to pip (Recommended for web dev)
  Pros: Faster, more packages available
  Cons: Might break compiled dependencies (numpy, scipy)
  Feasibility: 100% (all packages available)

Option 3: Keep conda for core, pip for extras (Current approach)
  Pros: Best of both worlds
  Cons: Requires careful management
  Risk: Medium (conflicts possible)

Based on your project (data science with PyTorch), I recommend Option 1.

Want me to generate the migration plan? This will show:
- Which packages to migrate
- What commands to run
- Which packages can't be migrated
- Estimated time: 10 minutes
```

---

## Common Patterns

### Pattern 1: "It works on my machine"
**Trigger**: Different behavior local vs CI/production
**Solution**: Compare environments, generate snapshot, standardize versions

### Pattern 2: "After upgrading X, Y broke"
**Trigger**: Version conflicts after updates
**Solution**: Show dependency tree, suggest compatible versions

### Pattern 3: "I can't install anything anymore"
**Trigger**: Broken environment from mixed pip/conda
**Solution**: Identify conflicts, suggest clean reinstall or migration

### Pattern 4: "Is my environment production-ready?"
**Trigger**: Pre-deployment checks
**Solution**: Run all diagnostics, validate dependencies, create snapshot
