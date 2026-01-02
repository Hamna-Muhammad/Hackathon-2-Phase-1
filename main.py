"""
Main entry point for the Todo Application.

This file allows running the application from the project root directory.
"""

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from cli.main import main

if __name__ == "__main__":
    main()