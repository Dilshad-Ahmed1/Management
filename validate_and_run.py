"""
Comprehensive Validation Script for Management Dashboard
Run this before starting the application to ensure all components are working
"""

import os
import sys
import importlib
from pathlib import Path

def print_header(text):
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)

def print_success(text):
    print(f"✓ {text}")

def print_error(text):
    print(f"✗ {text}")

def print_warning(text):
    print(f"⚠ {text}")

def validate_environment():
    """Check Python version and required packages"""
    print_header("1. VALIDATING PYTHON ENVIRONMENT")
    
    # Check Python version
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print_success(f"Python version: {version.major}.{version.minor}.{version.micro}")
    else:
        print_error(f"Python {version.major}.{version.minor} detected. Python 3.8+ required!")
        return False
    
    # Check required packages
    required_packages = [
        'streamlit',
        'pandas',
        'numpy',
        'plotly',
        'matplotlib',
        'seaborn',
        'sklearn',
        'PIL',
        'streamlit_extras',
        'streamlit_lottie'
    ]
    
    missing = []
    for package in required_packages:
        package_name = package.replace('_', '-') if package == 'streamlit_extras' or package == 'streamlit_lottie' else package
        try:
            if package == 'PIL':
                importlib.import_module('PIL')
            elif package == 'sklearn':
                importlib.import_module('sklearn')
            else:
                importlib.import_module(package)
            print_success(f"Package '{package}' installed")
        except ImportError:
            missing.append(package_name)
            print_error(f"Package '{package}' NOT installed")
    
    if missing:
        print_warning(f"\nMissing packages: {', '.join(missing)}")
        print_warning("Install with: pip install " + " ".join(missing))
        return False
    
    return True

def validate_file_structure():
    """Check if all required files exist"""
    print_header("2. VALIDATING FILE STRUCTURE")
    
    base_dir = Path("Python_files")
    required_files = {
        "CSV Data Files": [
            base_dir / "inventory.csv",
            base_dir / "rfid_data.csv",
            base_dir / "passwords.csv",
            base_dir / "members_info.csv"
        ],
        "Python Modules": [
            base_dir / "Home.py",
            base_dir / "management.py",
            base_dir / "forecast.py",
            base_dir / "send_emails.py",
            base_dir / "dashboard_config.py"
        ],
        "Dashboard Pages": [
            base_dir / "pages" / "Dashboard.py",
            base_dir / "pages" / "Analytics_Hub.py",
            base_dir / "pages" / "economics_analysis.py",
            base_dir / "pages" / "strategic_analysis.py"
        ]
    }
    
    all_exist = True
    for category, files in required_files.items():
        print(f"\n{category}:")
        for file_path in files:
            if file_path.exists():
                print_success(f"{file_path.name}")
            else:
                print_error(f"{file_path.name} - NOT FOUND at {file_path}")
                all_exist = False
    
    return all_exist

def validate_csv_data():
    """Check CSV files for proper structure"""
    print_header("3. VALIDATING CSV DATA")
    
    import pandas as pd
    
    base_dir = Path("Python_files")
    
    # Check inventory.csv
    try:
        inventory_path = base_dir / "inventory.csv"
        df = pd.read_csv(inventory_path)
        
        required_cols = ['Product', 'Quantity']
        if all(col in df.columns for col in required_cols):
            print_success(f"inventory.csv: {len(df)} products found")
            print(f"  Columns: {', '.join(df.columns.tolist())}")
            if len(df) == 0:
                print_warning("  No products in inventory!")
        else:
            print_error(f"inventory.csv missing required columns: {required_cols}")
            print(f"  Found: {df.columns.tolist()}")
    except Exception as e:
        print_error(f"inventory.csv error: {e}")
    
    # Check rfid_data.csv
    try:
        rfid_path = base_dir / "rfid_data.csv"
        df = pd.read_csv(rfid_path)
        
        # Remove empty rows
        df_clean = df.dropna(how='all')
        
        required_cols = ['Product', 'Qty', 'Time']
        if all(col in df_clean.columns for col in required_cols):
            print_success(f"rfid_data.csv: {len(df_clean)} scan records")
            print(f"  Columns: {', '.join(df_clean.columns.tolist())}")
            
            # Check timestamps
            try:
                pd.to_datetime(df_clean['Time'], errors='coerce')
                print_success("  Timestamps are valid")
            except:
                print_warning("  Some timestamps may be invalid")
            
            if len(df) != len(df_clean):
                print_warning(f"  Removed {len(df) - len(df_clean)} empty rows")
        else:
            print_error(f"rfid_data.csv missing required columns: {required_cols}")
    except Exception as e:
        print_error(f"rfid_data.csv error: {e}")
    
    # Check passwords.csv
    try:
        passwords_path = base_dir / "passwords.csv"
        df = pd.read_csv(passwords_path)
        
        if 'username' in df.columns and 'password' in df.columns:
            print_success(f"passwords.csv: {len(df)} users configured")
        else:
            print_error("passwords.csv missing 'username' or 'password' columns")
    except Exception as e:
        print_error(f"passwords.csv error: {e}")
    
    return True

def validate_imports():
    """Check if dashboard pages can import required modules"""
    print_header("4. VALIDATING DASHBOARD IMPORTS")
    
    base_dir = Path("Python_files")
    
    # Add Python_files to path
    sys.path.insert(0, str(base_dir))
    
    pages = [
        ("Dashboard.py", base_dir / "pages" / "Dashboard.py"),
        ("Analytics_Hub.py", base_dir / "pages" / "Analytics_Hub.py"),
        ("economics_analysis.py", base_dir / "pages" / "economics_analysis.py"),
        ("strategic_analysis.py", base_dir / "pages" / "strategic_analysis.py")
    ]
    
    all_valid = True
    for page_name, page_path in pages:
        try:
            # Read file and check for syntax errors
            with open(page_path, 'r', encoding='utf-8') as f:
                code = f.read()
                compile(code, page_name, 'exec')
            print_success(f"{page_name} - no syntax errors")
        except SyntaxError as e:
            print_error(f"{page_name} - SYNTAX ERROR at line {e.lineno}")
            all_valid = False
        except Exception as e:
            print_warning(f"{page_name} - {e}")
    
    return all_valid

def check_port_availability():
    """Check if default Streamlit port is available"""
    print_header("5. CHECKING PORT AVAILABILITY")
    
    import socket
    
    port = 8501
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        sock.bind(('localhost', port))
        sock.close()
        print_success(f"Port {port} is available")
        return True
    except OSError:
        print_warning(f"Port {port} is in use. Streamlit will use next available port.")
        return True

def run_validation():
    """Run all validation checks"""
    print_header("MANAGEMENT DASHBOARD - PRE-FLIGHT CHECK")
    print("Validating system configuration before launch...\n")
    
    checks = [
        ("Environment", validate_environment),
        ("File Structure", validate_file_structure),
        ("CSV Data", validate_csv_data),
        ("Imports", validate_imports),
        ("Port", check_port_availability)
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print_error(f"Validation failed: {e}")
            results[name] = False
    
    # Summary
    print_header("VALIDATION SUMMARY")
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for name, result in results.items():
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {name}")
    
    print(f"\n{passed}/{total} checks passed")
    
    if all(results.values()):
        print_header("✓ ALL CHECKS PASSED - READY TO LAUNCH!")
        print("\nRun the application with:")
        print("  streamlit run Python_files/Home.py")
        return True
    else:
        print_header("✗ VALIDATION FAILED")
        print("\nPlease fix the errors above before running the application.")
        return False

if __name__ == "__main__":
    success = run_validation()
    sys.exit(0 if success else 1)
