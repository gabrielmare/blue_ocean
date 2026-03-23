
import sys
from pathlib import Path

if __name__ == '__main__':
    # Add project root to sys.path to enable absolute imports
    project_root = Path(__file__).parent.parent.parent
    sys.path.insert(0, str(project_root))
    
    from script import execute
    execute()
