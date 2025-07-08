# FindingExcellence Mac Version - Setup Script

import os
import sys
import subprocess
import platform

def check_requirements():
    """Check if all requirements are met for installation."""
    print("Checking system requirements...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("Error: Python 3.8+ is required")
        return False
    
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    
    # Check if we're on macOS
    if platform.system() != "Darwin":
        print("Warning: This is the Mac version. You may want to use the Windows version instead.")
    else:
        print("✓ macOS detected")
    
    # Check if pip is available
    try:
        import pip
        print("✓ pip is available")
    except ImportError:
        print("Error: pip is not available")
        return False
    
    return True

def install_dependencies():
    """Install required Python packages."""
    print("Installing dependencies...")
    
    packages = [
        "pandas>=1.5.0",
        "openpyxl>=3.0.0",
        "tkcalendar>=1.6.0",
        "xlrd>=2.0.0",
        "pyinstaller>=5.0.0",
        "py2app>=0.28.0"
    ]
    
    for package in packages:
        try:
            print(f"Installing {package}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✓ {package} installed successfully")
        except subprocess.CalledProcessError:
            print(f"✗ Failed to install {package}")
            return False
    
    return True

def create_directories():
    """Create necessary directories."""
    print("Creating directories...")
    
    directories = [
        "build_resources/output",
        "build_resources/build",
        "dist",
        "logs"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"✓ Created {directory}")

def set_permissions():
    """Set proper permissions for scripts."""
    print("Setting permissions...")
    
    scripts = [
        "install_executable.sh",
        "build_resources/build.sh"
    ]
    
    for script in scripts:
        if os.path.exists(script):
            os.chmod(script, 0o755)
            print(f"✓ Set permissions for {script}")

def main():
    """Main setup function."""
    print("=" * 50)
    print("FindingExcellence Mac Version Setup")
    print("=" * 50)
    
    if not check_requirements():
        print("\nSetup failed. Please fix the requirements and try again.")
        return False
    
    if not install_dependencies():
        print("\nSetup failed. Could not install all dependencies.")
        return False
    
    create_directories()
    set_permissions()
    
    print("\n" + "=" * 50)
    print("Setup completed successfully!")
    print("=" * 50)
    print("\nNext steps:")
    print("1. Run: ./install_executable.sh")
    print("2. Or run directly: python3 main.py")
    print("\nFor building the app bundle:")
    print("cd build_resources && ./build.sh")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
