#!/usr/bin/env python3
"""
FindingExcellence Mac Version - Test Script

This script runs basic tests to verify the installation and functionality
of the FindingExcellence application on Mac OS.
"""

import sys
import os
import platform
import importlib
import tkinter as tk
from tkinter import ttk
import traceback

class TestRunner:
    """Test runner for FindingExcellence Mac Version."""
    
    def __init__(self):
        self.tests_passed = 0
        self.tests_failed = 0
        self.failures = []
    
    def run_test(self, test_name, test_func):
        """Run a single test function."""
        try:
            print(f"🧪 Testing {test_name}...", end=" ")
            test_func()
            print("✅ PASSED")
            self.tests_passed += 1
            return True
        except Exception as e:
            print(f"❌ FAILED: {str(e)}")
            self.tests_failed += 1
            self.failures.append((test_name, str(e)))
            return False
    
    def test_python_version(self):
        """Test Python version compatibility."""
        version = sys.version_info
        if version < (3, 8):
            raise Exception(f"Python 3.8+ required, found {version.major}.{version.minor}")
        return True
    
    def test_platform(self):
        """Test platform compatibility."""
        system = platform.system()
        if system != "Darwin":
            raise Exception(f"Expected macOS (Darwin), found {system}")
        return True
    
    def test_tkinter(self):
        """Test Tkinter availability."""
        root = tk.Tk()
        root.withdraw()  # Hide window
        root.destroy()
        return True
    
    def test_required_packages(self):
        """Test required Python packages."""
        packages = ['pandas', 'openpyxl', 'tkcalendar', 'xlrd']
        missing = []
        
        for package in packages:
            try:
                importlib.import_module(package)
            except ImportError:
                missing.append(package)
        
        if missing:
            raise Exception(f"Missing packages: {', '.join(missing)}")
        return True
    
    def test_core_modules(self):
        """Test core application modules."""
        modules = [
            'core.config_manager',
            'core.content_search',
            'core.excel_processor',
            'core.file_search'
        ]
        
        for module in modules:
            try:
                importlib.import_module(module)
            except ImportError as e:
                raise Exception(f"Cannot import {module}: {e}")
        return True
    
    def test_ui_modules(self):
        """Test UI modules."""
        modules = [
            'ui.main_window',
            'ui.search_panel',
            'ui.results_panel',
            'ui.content_search_panel',
            'ui.dialogs'
        ]
        
        for module in modules:
            try:
                importlib.import_module(module)
            except ImportError as e:
                raise Exception(f"Cannot import {module}: {e}")
        return True
    
    def test_utils_modules(self):
        """Test utility modules."""
        modules = [
            'utils.export',
            'utils.logging_setup'
        ]
        
        for module in modules:
            try:
                importlib.import_module(module)
            except ImportError as e:
                raise Exception(f"Cannot import {module}: {e}")
        return True
    
    def test_file_structure(self):
        """Test file structure and permissions."""
        required_files = [
            'main.py',
            'README.md',
            'LICENSE',
            'core/__init__.py',
            'ui/__init__.py',
            'utils/__init__.py',
            'build_resources/requirements.txt',
            'resources/app_icon.svg'
        ]
        
        missing = []
        for file_path in required_files:
            if not os.path.exists(file_path):
                missing.append(file_path)
        
        if missing:
            raise Exception(f"Missing files: {', '.join(missing)}")
        return True
    
    def test_mac_specific_features(self):
        """Test Mac-specific features."""
        # Test path expansion
        home_path = os.path.expanduser("~")
        if not home_path.startswith("/Users/"):
            raise Exception("Path expansion not working correctly")
        
        # Test default search paths
        default_paths = [
            os.path.join(home_path, "Documents"),
            os.path.join(home_path, "Downloads"),
            os.path.join(home_path, "Desktop")
        ]
        
        for path in default_paths:
            if not os.path.exists(path):
                raise Exception(f"Default search path not found: {path}")
        
        return True
    
    def test_configuration(self):
        """Test configuration system."""
        try:
            from core.config_manager import ConfigManager
            config = ConfigManager()
            
            # Test basic operations
            config.set('test_key', 'test_value')
            if config.get('test_key') != 'test_value':
                raise Exception("Configuration set/get failed")
            
            # Test Mac-specific paths
            search_paths = config.get_search_paths()
            if not search_paths:
                raise Exception("No default search paths configured")
            
            return True
        except Exception as e:
            raise Exception(f"Configuration test failed: {e}")
    
    def test_excel_processor(self):
        """Test Excel processor functionality."""
        try:
            from core.excel_processor import ExcelProcessor
            
            # Test supported extensions
            extensions = ExcelProcessor.SUPPORTED_EXTENSIONS
            expected = ('.xls', '.xlsx', '.xlsm')
            if extensions != expected:
                raise Exception(f"Unexpected supported extensions: {extensions}")
            
            return True
        except Exception as e:
            raise Exception(f"Excel processor test failed: {e}")
    
    def test_simple_ui_creation(self):
        """Test basic UI creation."""
        try:
            root = tk.Tk()
            root.withdraw()  # Hide window
            
            # Test basic widgets
            frame = ttk.Frame(root)
            label = ttk.Label(frame, text="Test")
            entry = ttk.Entry(frame)
            button = ttk.Button(frame, text="Test")
            
            # Test Mac-specific styling
            try:
                # This might fail on non-Mac systems, but that's ok
                root.tk.call('tk', 'scaling', 1.0)
            except:
                pass
            
            root.destroy()
            return True
        except Exception as e:
            raise Exception(f"UI creation test failed: {e}")
    
    def run_all_tests(self):
        """Run all tests."""
        print("🔍 FindingExcellence Mac Version - Test Suite")
        print("=" * 50)
        
        # System tests
        print("\n📋 System Tests:")
        self.run_test("Python Version", self.test_python_version)
        self.run_test("Platform Check", self.test_platform)
        self.run_test("Tkinter Availability", self.test_tkinter)
        
        # Package tests  
        print("\n📦 Package Tests:")
        self.run_test("Required Packages", self.test_required_packages)
        
        # Module tests
        print("\n🧩 Module Tests:")
        self.run_test("Core Modules", self.test_core_modules)
        self.run_test("UI Modules", self.test_ui_modules)
        self.run_test("Utils Modules", self.test_utils_modules)
        
        # File structure tests
        print("\n📁 File Structure Tests:")
        self.run_test("File Structure", self.test_file_structure)
        
        # Mac-specific tests
        print("\n🍎 Mac-Specific Tests:")
        self.run_test("Mac Features", self.test_mac_specific_features)
        
        # Functionality tests
        print("\n⚙️  Functionality Tests:")
        self.run_test("Configuration", self.test_configuration)
        self.run_test("Excel Processor", self.test_excel_processor)
        self.run_test("UI Creation", self.test_simple_ui_creation)
        
        # Summary
        print("\n" + "=" * 50)
        print("📊 Test Results:")
        print(f"✅ Tests Passed: {self.tests_passed}")
        print(f"❌ Tests Failed: {self.tests_failed}")
        print(f"📈 Success Rate: {self.tests_passed/(self.tests_passed+self.tests_failed)*100:.1f}%")
        
        if self.failures:
            print(f"\n❌ Failed Tests:")
            for test_name, error in self.failures:
                print(f"   • {test_name}: {error}")
        
        if self.tests_failed == 0:
            print("\n🎉 All tests passed! FindingExcellence is ready to use.")
            return True
        else:
            print(f"\n⚠️  {self.tests_failed} tests failed. Please fix the issues before using the application.")
            return False

def main():
    """Main test function."""
    try:
        # Change to the script directory
        script_dir = os.path.dirname(os.path.abspath(__file__))
        os.chdir(script_dir)
        
        runner = TestRunner()
        success = runner.run_all_tests()
        
        print("\n" + "=" * 50)
        if success:
            print("🚀 Ready to run: python3 main.py")
        else:
            print("🔧 Fix the issues above, then run the tests again")
        
        return 0 if success else 1
        
    except Exception as e:
        print(f"❌ Test runner failed: {e}")
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    sys.exit(main())
