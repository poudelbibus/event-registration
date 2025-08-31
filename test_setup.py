#!/usr/bin/env python3
"""
Test script to verify the Event Registration System setup.
Run this script to check if all required components are in place.
"""

import os
import sys

def check_files():
    """Check if all required files exist"""
    required_files = [
        'app.py',
        'requirements.txt',
        'README.md',
        'templates/base.html',
        'templates/index.html',
        'templates/event_detail.html',
        'templates/register_event.html',
        'templates/admin_register.html',
        'templates/admin_login.html',
        'templates/admin_dashboard.html',
        'templates/add_event.html',
        'templates/edit_event.html',
        'static/style.css'
    ]
    
    print("Checking required files...")
    missing_files = []
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✓ {file_path}")
        else:
            print(f"✗ {file_path} - MISSING")
            missing_files.append(file_path)
    
    if missing_files:
        print(f"\n❌ {len(missing_files)} files are missing!")
        return False
    else:
        print(f"\n✅ All {len(required_files)} required files are present!")
        return True

def check_python_dependencies():
    """Check if Python dependencies can be imported"""
    print("\nChecking Python dependencies...")
    
    dependencies = ['flask', 'mysql.connector']
    missing_deps = []
    
    for dep in dependencies:
        try:
            __import__(dep)
            print(f"✓ {dep}")
        except ImportError:
            print(f"✗ {dep} - NOT INSTALLED")
            missing_deps.append(dep)
    
    if missing_deps:
        print(f"\n❌ {len(missing_deps)} dependencies are missing!")
        print("Install them with: pip install -r requirements.txt")
        return False
    else:
        print(f"\n✅ All {len(dependencies)} dependencies are available!")
        return True

def main():
    """Main test function"""
    print("=" * 50)
    print("Event Registration System - Setup Test")
    print("=" * 50)
    
    files_ok = check_files()
    deps_ok = check_python_dependencies()
    
    print("\n" + "=" * 50)
    if files_ok and deps_ok:
        print("🎉 Setup test PASSED!")
        print("You can now run the application with: python app.py")
    else:
        print("❌ Setup test FAILED!")
        print("Please fix the issues above before running the application.")
    print("=" * 50)

if __name__ == "__main__":
    main()
