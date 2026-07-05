"""
AutoSub main entry point.

Allows running the package with: python -m autosub [gui|cli] [args]
"""

import sys
import multiprocessing
from pathlib import Path

# Add src directory to path for imports
src_path = Path(__file__).parent.parent
if str(src_path) not in sys.path:
    sys.path.insert(0, str(src_path))


def main():
    """Main entry point for the AutoSub package."""
    if len(sys.argv) > 1 and sys.argv[1] in ("cli", "command", "cmd"):
        # CLI mode
        from autosub.cli import main as cli_main
        sys.argv.pop(1)  # Remove "cli" from arguments
        return cli_main()
    else:
        # GUI mode (default)
        from autosub.gui import run
        return run()


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
