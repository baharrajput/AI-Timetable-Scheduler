#!/usr/bin/env python3
"""
🚀 QUICK START GUIDE - AI TIMETABLE SCHEDULER WEB UI

This script helps you get started with the web interface in 3 easy steps!
"""

import sys
import os
import subprocess
from pathlib import Path

def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def print_step(num, text):
    """Print numbered step"""
    print(f"\n📍 Step {num}: {text}")
    print("-" * 60)

def check_python():
    """Check Python version"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 7):
        print("❌ Python 3.7+ required")
        sys.exit(1)
    print(f"✓ Python {version.major}.{version.minor} found")

def check_venv():
    """Check if virtual environment exists"""
    venv_path = Path(".venv")
    if venv_path.exists():
        print("✓ Virtual environment found (.venv)")
        return True
    print("⚠ Virtual environment not found")
    return False

def install_dependencies():
    """Install Flask and dependencies"""
    print_step(1, "Install Dependencies")
    
    # Check if requirements_web.txt exists
    req_file = Path("requirements_web.txt")
    if not req_file.exists():
        print("❌ requirements_web.txt not found!")
        return False
    
    print("📦 Installing Flask and dependencies...")
    try:
        # Determine pip command based on OS
        if sys.platform == "win32":
            pip_cmd = ".venv\\Scripts\\pip"
        else:
            pip_cmd = ".venv/bin/pip"
        
        # Install requirements
        result = subprocess.run(
            [pip_cmd, "install", "-q", "-r", "requirements_web.txt"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("✓ Dependencies installed successfully")
            return True
        else:
            print(f"❌ Installation failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def run_server():
    """Run Flask server"""
    print_step(2, "Start Web Server")
    
    print("🚀 Starting Flask server...")
    print("   URL: http://localhost:5000")
    print("   Press Ctrl+C to stop\n")
    
    try:
        # Determine python command based on OS
        if sys.platform == "win32":
            python_cmd = ".venv\\Scripts\\python"
        else:
            python_cmd = ".venv/bin/python"
        
        # Run Flask app
        subprocess.run([python_cmd, "app.py"])
    except KeyboardInterrupt:
        print("\n\n✓ Server stopped")
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    return True

def main():
    """Main execution"""
    print_header("🎨 AI TIMETABLE SCHEDULER - WEB UI")
    print("Welcome! This script will help you start the web interface.\n")
    
    # Check prerequisites
    print("Checking prerequisites...")
    check_python()
    if not check_venv():
        print("\n❌ Please set up virtual environment first:")
        print("   python -m venv .venv")
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Show next steps
    print_step(3, "Open Web Browser")
    print("""
When the server starts, open your browser and go to:

    🌐 http://localhost:5000

You should see the professional dashboard!
    """)
    
    print("\n" + "="*60)
    print("  STARTING SERVER...")
    print("="*60)
    
    # Run server
    run_server()
    
    print("\n" + "="*60)
    print("  THANKS FOR USING AI TIMETABLE SCHEDULER! 🎉")
    print("="*60 + "\n")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nExiting...")
        sys.exit(0)
