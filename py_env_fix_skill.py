#!/usr/bin/env python3
"""
Python Environment Doctor Skill (py-env-fix)
Powered by conda-lens

This module provides intelligent Python environment diagnostics and fixing
for Claude Code users.
"""

import json
import subprocess
import sys
from typing import Dict, List, Optional, Tuple
from pathlib import Path


class PyEnvFixSkill:
    """Main skill class for Python environment diagnostics and fixing."""

    def __init__(self):
        self.conda_lens_installed = False
        self.diagnostic_results = []
        self.context = {}

    def check_and_install_conda_lens(self) -> Tuple[bool, str]:
        """
        Check if conda-lens is installed, install if missing.

        Returns:
            (success, message) tuple
        """
        try:
            result = subprocess.run(
                ["conda-lens", "--help"],
                capture_output=True,
                text=True,
                timeout=5
            )
            if result.returncode == 0:
                self.conda_lens_installed = True
                return True, "conda-lens is already installed"
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass

        # Install conda-lens
        print("Installing conda-lens...")
        try:
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", "conda-lens"],
                capture_output=True,
                text=True,
                timeout=60
            )
            if result.returncode == 0:
                self.conda_lens_installed = True
                return True, "Successfully installed conda-lens"
            else:
                return False, f"Failed to install: {result.stderr}"
        except Exception as e:
            return False, f"Installation error: {str(e)}"

    def run_diagnostics(self, mode: str = "full") -> Dict:
        """
        Run conda-lens diagnostics.

        Args:
            mode: "quick" for inspect only, "full" for complete diagnostics

        Returns:
            Dictionary with diagnostic results
        """
        if not self.conda_lens_installed:
            return {"error": "conda-lens not installed"}

        command = ["conda-lens", "diagnose" if mode == "full" else "inspect"]

        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=30
            )

            return {
                "success": result.returncode == 0,
                "output": result.stdout,
                "errors": result.stderr,
                "exit_code": result.returncode
            }
        except Exception as e:
            return {"error": str(e)}

    def parse_diagnostic_output(self, output: str) -> Dict[str, List[str]]:
        """
        Parse conda-lens diagnostic output into structured data.

        Returns:
            Dictionary with 'errors', 'warnings', 'info' lists
        """
        issues = {
            "errors": [],
            "warnings": [],
            "info": []
        }

        current_section = None
        lines = output.split("\n")

        for line in lines:
            line = line.strip()

            # Detect severity level
            if "ERROR:" in line:
                current_section = "errors"
                issues["errors"].append(line)
            elif "WARNING:" in line:
                current_section = "warnings"
                issues["warnings"].append(line)
            elif "INFO:" in line:
                current_section = "info"
                issues["info"].append(line)
            elif current_section and line and not line.startswith("╭") and not line.startswith("╰"):
                issues[current_section].append(line)

        return issues

    def gather_context(self) -> Dict:
        """
        Gather contextual information from the project.

        Returns:
            Dictionary with context information
        """
        context = {
            "has_requirements": False,
            "has_environment_yml": False,
            "python_files": [],
            "requirements_content": None,
            "environment_yml_content": None
        }

        cwd = Path.cwd()

        # Check for requirements.txt
        req_file = cwd / "requirements.txt"
        if req_file.exists():
            context["has_requirements"] = True
            try:
                context["requirements_content"] = req_file.read_text()[:500]
            except:
                pass

        # Check for environment.yml
        env_file = cwd / "environment.yml"
        if env_file.exists():
            context["has_environment_yml"] = True
            try:
                context["environment_yml_content"] = env_file.read_text()[:500]
            except:
                pass

        # Find Python files
        py_files = list(cwd.glob("*.py"))[:5]
        context["python_files"] = [str(f.name) for f in py_files]

        return context

    def generate_conversational_response(
        self,
        issues: Dict[str, List[str]],
        context: Dict
    ) -> str:
        """
        Generate a conversational response from diagnostic results.

        Args:
            issues: Parsed diagnostic issues
            context: Project context

        Returns:
            Conversational explanation string
        """
        response_parts = []

        # Header
        total_issues = len(issues["errors"]) + len(issues["warnings"]) + len(issues["info"])

        if total_issues == 0:
            return "Great news! Your Python environment looks healthy. All diagnostic checks passed."

        response_parts.append(f"I found {total_issues} issue(s) in your Python environment:")
        response_parts.append("")

        # Errors (critical)
        if issues["errors"]:
            response_parts.append(f"CRITICAL ISSUES ({len(issues['errors'])} found):")
            for i, error in enumerate(issues["errors"][:3], 1):
                response_parts.append(f"{i}. {error}")
            if len(issues["errors"]) > 3:
                response_parts.append(f"   ... and {len(issues['errors']) - 3} more")
            response_parts.append("")

        # Warnings
        if issues["warnings"]:
            response_parts.append(f"WARNINGS ({len(issues['warnings'])} found):")
            for i, warning in enumerate(issues["warnings"][:2], 1):
                response_parts.append(f"{i}. {warning}")
            if len(issues["warnings"]) > 2:
                response_parts.append(f"   ... and {len(issues['warnings']) - 2} more")
            response_parts.append("")

        # Context-aware suggestions
        response_parts.append("RECOMMENDED ACTIONS:")

        if "Version Conflict" in str(issues["errors"]):
            response_parts.append("- Run: conda install --update-all")
            response_parts.append("  OR: pip install --upgrade <conflicting-package>")

        if "Missing Dependency" in str(issues["errors"]):
            response_parts.append("- Install missing packages from requirements.txt")
            if context.get("has_requirements"):
                response_parts.append("  $ pip install -r requirements.txt")

        if "Duplicate" in str(issues["warnings"]):
            response_parts.append("- Remove duplicate packages:")
            response_parts.append("  $ pip uninstall <package> && conda install <package>")

        response_parts.append("")
        response_parts.append("Would you like me to:")
        response_parts.append("1. Show detailed fix options for each issue")
        response_parts.append("2. Automatically fix safe issues")
        response_parts.append("3. Generate an environment snapshot for your team")

        return "\n".join(response_parts)

    def suggest_fixes(self, issue_type: str, details: str) -> List[Dict]:
        """
        Generate fix suggestions for a specific issue.

        Args:
            issue_type: Type of issue (version_conflict, missing_dep, etc.)
            details: Details about the issue

        Returns:
            List of fix options with commands and descriptions
        """
        fixes = []

        if "version" in issue_type.lower() and "conflict" in issue_type.lower():
            fixes = [
                {
                    "option": 1,
                    "description": "Let conda handle all packages (safest)",
                    "command": "conda install -c conda-forge <packages>",
                    "pros": "Handles dependencies properly, most reliable",
                    "cons": "Slower than pip, may not have latest versions"
                },
                {
                    "option": 2,
                    "description": "Update conflicting packages with pip",
                    "command": "pip install --upgrade <packages>",
                    "pros": "Fast, gets latest versions",
                    "cons": "May create new conflicts"
                },
                {
                    "option": 3,
                    "description": "Pin specific versions in requirements.txt",
                    "command": "echo '<package>==<version>' >> requirements.txt",
                    "pros": "Reproducible, explicit control",
                    "cons": "Manual maintenance required"
                }
            ]

        elif "missing" in issue_type.lower():
            fixes = [
                {
                    "option": 1,
                    "description": "Install missing packages",
                    "command": "pip install <missing-package>",
                    "pros": "Quick and simple",
                    "cons": "May install incompatible versions"
                },
                {
                    "option": 2,
                    "description": "Install from requirements.txt",
                    "command": "pip install -r requirements.txt",
                    "pros": "Installs all required packages at once",
                    "cons": "May fail if requirements.txt is outdated"
                }
            ]

        elif "duplicate" in issue_type.lower():
            fixes = [
                {
                    "option": 1,
                    "description": "Remove pip version, keep conda",
                    "command": "pip uninstall <package> && conda install <package>",
                    "pros": "Unified package management",
                    "cons": "Conda may be slower"
                },
                {
                    "option": 2,
                    "description": "Remove conda version, keep pip",
                    "command": "conda remove <package> && pip install <package>",
                    "pros": "Faster updates with pip",
                    "cons": "Lose conda dependency tracking"
                }
            ]

        return fixes

    def execute_fix(self, command: str) -> Tuple[bool, str]:
        """
        Execute a fix command.

        Args:
            command: Shell command to execute

        Returns:
            (success, output/error) tuple
        """
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=120
            )
            return result.returncode == 0, result.stdout + result.stderr
        except Exception as e:
            return False, str(e)

    def validate_fix(self) -> Dict:
        """
        Re-run diagnostics to validate the fix worked.

        Returns:
            Dictionary with validation results
        """
        print("Validating fix...")
        return self.run_diagnostics(mode="full")


def main():
    """Main entry point for the skill."""
    skill = PyEnvFixSkill()

    # Step 1: Check/install conda-lens
    print("Checking conda-lens installation...")
    success, message = skill.check_and_install_conda_lens()
    print(message)

    if not success:
        print("ERROR: Could not install conda-lens")
        return

    # Step 2: Run diagnostics
    print("\nRunning diagnostics...")
    results = skill.run_diagnostics(mode="full")

    if "error" in results:
        print(f"ERROR: {results['error']}")
        return

    # Step 3: Parse results
    issues = skill.parse_diagnostic_output(results["output"])

    # Step 4: Gather context
    context = skill.gather_context()

    # Step 5: Generate conversational response
    response = skill.generate_conversational_response(issues, context)
    print("\n" + "="*80)
    print(response)
    print("="*80)


if __name__ == "__main__":
    main()
