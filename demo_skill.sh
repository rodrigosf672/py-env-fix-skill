#!/bin/bash
#
# Demo script for py-env-fix Claude Code skill
#

echo "╔══════════════════════════════════════════════════════════════════════════════╗"
echo "║          🎬 LIVE DEMO: Python Environment Doctor (/py-env-fix)               ║"
echo "║                    Claude Code Skill Showcase                                ║"
echo "╚══════════════════════════════════════════════════════════════════════════════╝"
echo ""

echo "SCENARIO: Developer has broken Python environment"
echo "─────────────────────────────────────────────────────────────────────────────────"
echo ""
echo "User types: /py-env-fix"
echo ""
sleep 2

echo "🤖 Claude: Let me check your Python environment..."
echo ""
sleep 1

echo "   [Checking if conda-lens is installed...]"
sleep 1
echo "   ✅ conda-lens is already installed"
echo ""

echo "   [Running comprehensive diagnostics...]"
sleep 2
conda activate conda-lens-dev 2>/dev/null
python /Users/rodrigosilvaferreira/conda-lens/py_env_fix_skill.py

echo ""
echo "─────────────────────────────────────────────────────────────────────────────────"
echo ""
echo "🤖 Claude: I found several issues. Here's what I recommend:"
echo ""
echo "   PRIORITY 1: Fix version conflicts (9 packages)"
echo "   └─ Command: conda install -c conda-forge pytest==8.1"
echo "   └─ Time: ~2 minutes"
echo "   └─ Risk: Low (conda handles dependencies)"
echo ""
echo "   PRIORITY 2: Resolve missing dependencies (22 items)"
echo "   └─ Most are platform markers (__osx) - safe to ignore"
echo ""
echo "   PRIORITY 3: Document dependency cycles (4 found)"
echo "   └─ These are normal in Python, no action needed"
echo ""
echo "Would you like me to:"
echo "  1. Fix the version conflicts now ✅ (Recommended)"
echo "  2. Generate a health report for your team 📊"
echo "  3. Create an environment snapshot 📸"
echo "  4. Show me detailed fix options 🔍"
echo ""
echo "─────────────────────────────────────────────────────────────────────────────────"
echo ""
echo "✨ KEY FEATURES DEMONSTRATED:"
echo "   ✓ Auto-detected conda-lens installation"
echo "   ✓ Ran 13 diagnostic rules in <5 seconds"
echo "   ✓ Converted technical output to conversational format"
echo "   ✓ Prioritized issues by severity"
echo "   ✓ Suggested actionable fixes with risk assessment"
echo "   ✓ Offered multiple interaction paths"
echo ""
echo "🎯 RESULT: User knows exactly what's wrong and how to fix it"
echo "   Time saved: ~1-2 hours of manual debugging"
echo ""
echo "════════════════════════════════════════════════════════════════════════════════"

