# Installation Guide

## Prerequisites

- Python 3.9 or higher
- pip or conda package manager
- Claude Code CLI installed

## Step 1: Install conda-lens

The `/py-env-fix` skill requires conda-lens as its diagnostic engine.

### Option 1: pip (Recommended)
```bash
pip install conda-lens
```

### Option 2: conda
```bash
conda install -c conda-forge conda-lens
```

### Option 3: Let the skill auto-install
The skill will automatically install conda-lens on first use if it's not found.

## Step 2: Add Skill to Claude Code

### Method 1: Manual Installation

1. **Find your Claude Code skills directory:**
   ```bash
   # Default location on macOS/Linux
   ~/.claude/skills/

   # Default location on Windows
   %USERPROFILE%\.claude\skills\
   ```

2. **Create the skill directory:**
   ```bash
   mkdir -p ~/.claude/skills/py-env-fix
   ```

3. **Copy the skill files:**
   ```bash
   cp py_env_fix_skill.py ~/.claude/skills/py-env-fix/
   cp py-env-fix-skill.md ~/.claude/skills/py-env-fix/
   ```

4. **Verify installation:**
   ```bash
   ls ~/.claude/skills/py-env-fix/
   # Should show: py_env_fix_skill.py  py-env-fix-skill.md
   ```

### Method 2: Automated Installation (Coming Soon)

We're working on a one-command installer:
```bash
claude-code install-skill py-env-fix
```

## Step 3: Test the Skill

Open Claude Code and try:
```
/py-env-fix --quick
```

You should see:
```
Checking conda-lens installation...
✓ conda-lens is already installed

Running quick environment health check...
[Diagnostic output]
```

## Troubleshooting

### Issue: "conda-lens not found"

**Solution 1: Install manually**
```bash
pip install conda-lens
```

**Solution 2: Use auto-install**
Just run the skill - it will install conda-lens automatically.

### Issue: "Permission denied when installing conda-lens"

**Solution: Use user installation**
```bash
pip install --user conda-lens
```

### Issue: "Skill not recognized by Claude Code"

**Check:**
1. Skill files are in the correct directory: `~/.claude/skills/py-env-fix/`
2. Files have correct names: `py_env_fix_skill.py` and `py-env-fix-skill.md`
3. Restart Claude Code after adding the skill

### Issue: "Python version too old"

**Check your Python version:**
```bash
python --version
```

**Solution: Upgrade Python**
- Minimum required: Python 3.9
- Recommended: Python 3.11+

## Verification

To verify everything is working:

1. **Check conda-lens:**
   ```bash
   conda-lens --version
   ```

2. **Test diagnostics:**
   ```bash
   conda-lens inspect
   ```

3. **Run the demo:**
   ```bash
   ./demo_skill.sh
   ```

4. **Try in Claude Code:**
   ```
   /py-env-fix --quick
   ```

## Updating

To update the skill to the latest version:

1. **Update conda-lens:**
   ```bash
   pip install --upgrade conda-lens
   ```

2. **Update skill files:**
   ```bash
   cd py-env-fix-skill
   git pull origin main
   cp py_env_fix_skill.py ~/.claude/skills/py-env-fix/
   cp py-env-fix-skill.md ~/.claude/skills/py-env-fix/
   ```

## Uninstallation

To remove the skill:

```bash
# Remove skill files
rm -rf ~/.claude/skills/py-env-fix/

# Optionally, uninstall conda-lens
pip uninstall conda-lens
```

## Platform-Specific Notes

### macOS
- Use Homebrew Python if possible: `brew install python@3.11`
- Apple Silicon (M1/M2): conda-lens fully supports ARM architecture

### Linux
- Install Python development headers: `sudo apt install python3-dev`
- Some distributions require `python3-pip`

### Windows
- Use Windows Terminal or PowerShell for best experience
- Path separators are `\` instead of `/`
- Skill directory: `%USERPROFILE%\.claude\skills\py-env-fix\`

## Next Steps

After installation:

1. Read [examples/skill_examples.md](examples/skill_examples.md) for usage examples
2. Try the demo script: `./demo_skill.sh`
3. Check out the [README.md](README.md) for all features
4. Join discussions at [conda-lens GitHub](https://github.com/rodrigosf672/conda-lens)

## Support

- **Issues**: https://github.com/rodrigosf672/conda-lens/issues
- **Discussions**: https://github.com/rodrigosf672/conda-lens/discussions
- **Documentation**: https://github.com/rodrigosf672/conda-lens
