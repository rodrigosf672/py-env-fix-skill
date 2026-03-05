# Contributing to Python Environment Doctor Skill

Thank you for your interest in contributing! This skill is built on top of [conda-lens](https://github.com/rodrigosf672/conda-lens), so contributions can be made at either level.

## How to Contribute

### Report Issues

Found a bug or have a feature request?

1. **Check existing issues** at [conda-lens/issues](https://github.com/rodrigosf672/conda-lens/issues)
2. **Create a new issue** with:
   - Clear description of the problem
   - Steps to reproduce
   - Expected vs actual behavior
   - Your environment (Python version, OS, package managers)

### Suggest Features

Have an idea for improvement?

1. **Start a discussion** at [conda-lens/discussions](https://github.com/rodrigosf672/conda-lens/discussions)
2. **Describe your use case**:
   - What problem does it solve?
   - Who would benefit?
   - Example scenarios

### Contribute Code

#### Skill-Level Contributions

For changes to the Claude Code skill interface:

1. **Fork this repository**
2. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes**:
   - Update `py_env_fix_skill.py` for skill logic
   - Update `py-env-fix-skill.md` for skill definition
   - Update `README.md` for documentation
4. **Test thoroughly**:
   ```bash
   python py_env_fix_skill.py
   ```
5. **Submit a Pull Request**:
   - Clear description of changes
   - Link to related issues
   - Test results

#### Core Diagnostic Contributions

For changes to diagnostic rules or core functionality:

1. **Contribute to conda-lens** at https://github.com/rodrigosf672/conda-lens
2. **Follow conda-lens contribution guidelines**
3. **The skill will automatically benefit** from conda-lens improvements

## Development Setup

### Prerequisites

```bash
# Clone the repository
git clone https://github.com/yourusername/py-env-fix-skill.git
cd py-env-fix-skill

# Install dependencies
pip install conda-lens

# Run tests
python py_env_fix_skill.py
```

### Testing

Before submitting a PR:

1. **Test the skill locally**:
   ```bash
   # Test basic functionality
   python py_env_fix_skill.py

   # Test with different scenarios
   ./demo_skill.sh
   ```

2. **Test in Claude Code**:
   ```bash
   # Copy to your skills directory
   cp py_env_fix_skill.py ~/.claude/skills/py-env-fix/

   # Test in Claude Code
   /py-env-fix --quick
   ```

3. **Test edge cases**:
   - Empty environment
   - Healthy environment
   - Multiple conflicts
   - Different package managers

## Code Style

### Python Code

- Follow PEP 8 style guide
- Use type hints where possible
- Add docstrings to functions
- Keep functions focused and small

Example:
```python
def parse_diagnostic_output(self, output: str) -> Dict[str, List[str]]:
    """
    Parse conda-lens diagnostic output into structured data.

    Args:
        output: Raw diagnostic output string

    Returns:
        Dictionary with 'errors', 'warnings', 'info' lists
    """
    # Implementation
```

### Documentation

- Clear, concise explanations
- Real-world examples
- Code snippets with context
- Before/after comparisons

### Commit Messages

- Use present tense: "Add feature" not "Added feature"
- Be descriptive: "Fix version conflict detection" not "Fix bug"
- Reference issues: "Fix #123: Handle empty environments"

Example:
```
Add CUDA diagnostics to skill

- Detects CUDA/PyTorch version mismatches
- Suggests appropriate PyTorch installation commands
- Handles multiple GPU configurations

Closes #45
```

## Areas for Contribution

### High Priority

1. **More Real-World Examples**
   - Add common scenarios to `examples/skill_examples.md`
   - Cover edge cases
   - Include different tech stacks

2. **Improved Conversational Responses**
   - Better natural language generation
   - Context-aware suggestions
   - More educational explanations

3. **Better Error Handling**
   - Graceful failures
   - Helpful error messages
   - Recovery suggestions

### Medium Priority

1. **Interactive Features**
   - Step-by-step guided fixes
   - Rollback mechanisms
   - Environment comparison tools

2. **Team Collaboration**
   - Better snapshot formats
   - Environment diff visualization
   - CI/CD integration guides

3. **Documentation**
   - Video tutorials
   - More screenshots
   - FAQ section

### Nice to Have

1. **Performance**
   - Faster diagnostics
   - Better caching
   - Progress indicators

2. **Platform Support**
   - Windows-specific testing
   - Docker environment support
   - Cloud environment detection

3. **Integrations**
   - VS Code extension
   - GitHub Actions
   - Pre-commit hooks

## Pull Request Process

1. **Fork and create branch**
2. **Make your changes**
3. **Test thoroughly**
4. **Update documentation**
5. **Submit PR with**:
   - Clear title and description
   - List of changes
   - Test results
   - Screenshots (if UI changes)
   - Link to related issues

### PR Review Checklist

Before submitting, ensure:

- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] Documentation is updated
- [ ] Examples are included
- [ ] Commit messages are clear
- [ ] No breaking changes (or clearly documented)

## Community Guidelines

### Be Respectful

- Constructive feedback
- Assume good intentions
- Help others learn
- Celebrate contributions

### Be Collaborative

- Discuss before major changes
- Ask questions
- Share knowledge
- Give credit

### Be Patient

- Reviews take time
- Maintainers are volunteers
- Not all PRs will be merged
- Learn from feedback

## Recognition

Contributors are recognized in:
- GitHub contributors page
- Release notes
- README.md (for major contributions)

## Questions?

- **General questions**: [Discussions](https://github.com/rodrigosf672/conda-lens/discussions)
- **Bug reports**: [Issues](https://github.com/rodrigosf672/conda-lens/issues)
- **Security issues**: Email maintainers privately

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for making Python development better for everyone! 🚀
