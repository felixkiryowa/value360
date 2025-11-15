#!/usr/bin/env python3
"""
Simple script to run the Universal Asset Valuation web app
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing packages: {e}")
        return False

def run_streamlit_app():
    """Run the Streamlit app"""
    print("Starting Universal Asset Valuation System...")
    print("🌐 The app will open in your web browser")
    print("📍 URL: http://localhost:8501")
    print("\nTo stop the app, press Ctrl+C in this terminal")
    print("-" * 50)
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])
    except KeyboardInterrupt:
        print("\n👋 App stopped by user")
    except FileNotFoundError:
        print("❌ Streamlit not found. Installing...")
        if install_requirements():
            subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])

if __name__ == "__main__":
    print("🚀 Universal Asset Valuation System Launcher")
    print("=" * 50)
    
    # Check if requirements.txt exists
    if not os.path.exists("requirements.txt"):
        print("❌ requirements.txt not found!")
        sys.exit(1)
    
    # Check if app.py exists
    if not os.path.exists("app.py"):
        print("❌ app.py not found!")
        sys.exit(1)
    
    # Ask user if they want to install requirements
    install = input("Install/update required packages? (y/n): ").lower().strip()
    if install in ['y', 'yes']:
        if not install_requirements():
            sys.exit(1)
    
    # Run the app
    run_streamlit_app()