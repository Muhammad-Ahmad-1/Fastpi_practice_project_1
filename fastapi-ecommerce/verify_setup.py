import sys
import os

# Add app directory to sys.path to simulate running from inside app or if structure requires it
# But first try without modification to see if it fails as expected

try:
    from app import main
    print("Successfully imported app.main from root")
except ImportError as e:
    print(f"Failed to import app.main from root: {e}")
    # Try adding app to path
    sys.path.append(os.path.join(os.getcwd(), 'app'))
    try:
        import main
        print("Successfully imported main by adding app to path")
    except ImportError as e2:
        print(f"Failed to import even after adding app to path: {e2}")
    except Exception as e3:
        print(f"Other error: {e3}")
except Exception as e:
    print(f"Other error during root import: {e}")
