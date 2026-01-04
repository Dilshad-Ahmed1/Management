"""
Quick verification script for the dashboard pages
Run this to check if all imports and basic functionality work
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Python_files'))

def test_imports():
    """Test if all required packages are available"""
    print("Testing imports...")
    
    try:
        import streamlit as st
        print("✓ Streamlit")
    except ImportError as e:
        print(f"✗ Streamlit: {e}")
        return False
    
    try:
        import pandas as pd
        print("✓ Pandas")
    except ImportError as e:
        print(f"✗ Pandas: {e}")
        return False
    
    try:
        import plotly.graph_objects as go
        import plotly.express as px
        print("✓ Plotly")
    except ImportError as e:
        print(f"✗ Plotly: {e}")
        return False
    
    try:
        import numpy as np
        print("✓ NumPy")
    except ImportError as e:
        print(f"✗ NumPy: {e}")
        return False
    
    try:
        import seaborn as sns
        print("✓ Seaborn")
    except ImportError as e:
        print(f"✗ Seaborn: {e}")
        return False
    
    try:
        import matplotlib.pyplot as plt
        print("✓ Matplotlib")
    except ImportError as e:
        print(f"✗ Matplotlib: {e}")
        return False
    
    return True

def test_file_structure():
    """Check if all dashboard files exist"""
    print("\nChecking file structure...")
    
    files_to_check = [
        'Python_files/pages/Dashboard.py',
        'Python_files/pages/Analytics_Hub.py',
        'Python_files/pages/__init__.py',
        'Python_files/inventory.csv',
        'Python_files/rfid_data.csv'
    ]
    
    all_exist = True
    for file in files_to_check:
        if os.path.exists(file):
            print(f"✓ {file}")
        else:
            print(f"✗ {file} - NOT FOUND")
            all_exist = False
    
    return all_exist

def main():
    print("=" * 60)
    print("Dashboard Pages Verification Script")
    print("=" * 60)
    
    imports_ok = test_imports()
    files_ok = test_file_structure()
    
    print("\n" + "=" * 60)
    if imports_ok and files_ok:
        print("✓ All checks passed! Dashboard is ready to run.")
        print("\nTo start the dashboard, run:")
        print("  cd Python_files")
        print("  streamlit run Home.py")
    else:
        print("✗ Some checks failed. Please review the errors above.")
        if not imports_ok:
            print("\nTo install missing packages:")
            print("  pip install -r requirements.txt")
    print("=" * 60)

if __name__ == "__main__":
    main()
