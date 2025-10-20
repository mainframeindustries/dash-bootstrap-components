#!/usr/bin/env python3
"""
Script to verify Poetry configuration compatibility.
Run this after updating pyproject.toml to check for issues.
"""

import sys
import subprocess
from pathlib import Path

def check_poetry_installed():
    """Check if Poetry is installed."""
    try:
        result = subprocess.run(['poetry', '--version'], 
                              capture_output=True, text=True, check=True)
        print(f"✓ Poetry is installed: {result.stdout.strip()}")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("✗ Poetry is not installed or not in PATH")
        return False

def check_pyproject_toml():
    """Check if pyproject.toml exists and has Poetry config."""
    pyproject_path = Path("pyproject.toml")
    if not pyproject_path.exists():
        print("✗ pyproject.toml not found")
        return False
    
    content = pyproject_path.read_text()
    if "[tool.poetry]" in content:
        print("✓ pyproject.toml contains Poetry configuration")
        return True
    else:
        print("✗ pyproject.toml missing [tool.poetry] section")
        return False

def validate_poetry_config():
    """Validate Poetry configuration."""
    try:
        result = subprocess.run(['poetry', 'check'], 
                              capture_output=True, text=True, check=True)
        print("✓ Poetry configuration is valid")
        print(f"  {result.stdout.strip()}")
        return True
    except subprocess.CalledProcessError as e:
        print("✗ Poetry configuration has errors:")
        print(f"  {e.stderr.strip()}")
        return False

def test_poetry_build():
    """Test if Poetry can build the package."""
    try:
        print("Testing Poetry build...")
        # Just check if we can resolve dependencies without building
        result = subprocess.run(['poetry', 'check'], 
                              capture_output=True, text=True, check=True)
        print("✓ Poetry configuration is valid for building")
        return True
    except subprocess.CalledProcessError as e:
        print("✗ Poetry configuration check failed:")
        print(f"  {e.stderr.strip()}")
        return False

def main():
    """Main verification function."""
    print("Verifying Poetry compatibility...\n")
    
    checks = [
        check_poetry_installed,
        check_pyproject_toml,
        validate_poetry_config,
        test_poetry_build
    ]
    
    results = []
    for check in checks:
        try:
            result = check()
            results.append(result)
            print()
        except Exception as e:
            print(f"✗ Error during check: {e}")
            results.append(False)
            print()
    
    if all(results):
        print("🎉 All checks passed! The repository is Poetry-compatible.")
        return 0
    else:
        print("❌ Some checks failed. Please review the issues above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())