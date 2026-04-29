#!/usr/bin/env python3
"""Desktop entry point for the LAP Stamper GUI."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from app.gui import main

if __name__ == "__main__":
    main()
