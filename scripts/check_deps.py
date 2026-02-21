"""
TypeTutor Dependency Checker
----------------------------
This script verifies that all Python dependencies listed in 'requirements.txt'
are installed and available in the current environment.

It performs a basic check for package existence using pkg_resources,
which is useful for validating the setup before starting application
development or build processes.
"""

import sys
import pkg_resources
import re
import os

def check_requirements(requirements_file='requirements.txt'):
    """
    Parses the requirements file and checks if each package is installed.
    
    Args:
        requirements_file (str): Path to the requirements.txt file.
        
    Returns:
        bool: True if all dependencies are found, False otherwise.
    """
    requirements = []
    
    # 1. Parse the requirements.txt file
    try:
        with open(requirements_file, 'r') as f:
            for line in f:
                line = line.strip()
                # Skip empty lines and comments
                if not line or line.startswith('#'):
                    continue
                # Extract the package name using a regular expression
                # This handles formats like 'package==version', 'package>=version', etc.
                match = re.match(r'^([a-zA-Z0-9_\-\[\]]+)', line)
                if match:
                    requirements.append(match.group(1))
    except FileNotFoundError:
        print(f"Error: {requirements_file} not found.")
        return False

    # 2. Check each package for existence in the current environment
    missing = []
    for req in requirements:
        try:
            # pkg_resources.require() checks for both existence and version compatibility
            pkg_resources.require(req)
        except (pkg_resources.DistributionNotFound, pkg_resources.VersionConflict):
            # Fallback: check if the package is installed at all, regardless of version
            try:
                pkg_resources.get_distribution(req)
            except pkg_resources.DistributionNotFound:
                missing.append(req)

    # 3. Report findings
    if missing:
        print(f"Missing dependencies: {', '.join(missing)}")
        print("Please run: pip install -r requirements.txt")
        return False
    else:
        print("All dependencies are satisfied (or at least installed).")
        return True

if __name__ == '__main__':
    # Ensure the script runs relative to the project root
    sys.path.insert(0, os.getcwd())
    
    # Execute the check and exit with appropriate status code
    if not check_requirements():
        sys.exit(1)
    sys.exit(0)
