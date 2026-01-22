"""
Legacy app.py file - redirects to new modular structure.

For the new modular architecture, run:
    streamlit run app/streamlit_app.py

This file is kept for backward compatibility.
"""

import sys
from pathlib import Path

# Add the project root to the path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Import and run the new app
if __name__ == "__main__":
    print("=" * 70)
    print("NOTICE: You're running the legacy app.py file.")
    print("The project has been restructured into modular components.")
    print()
    print("Please use the new entry point:")
    print("    streamlit run app/streamlit_app.py")
    print()
    print("Redirecting to new app...")
    print("=" * 70)
    print()
    
    # Import the new app
    from app.streamlit_app import main
    main()
