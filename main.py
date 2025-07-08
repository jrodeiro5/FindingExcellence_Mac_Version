"""
Main entry point for the FindingExcellence application (Mac Version).

This script initializes the application, sets up logging,
and launches the main user interface optimized for Mac OS.
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os
import traceback
import platform

from ui.main_window import ExcelFinderApp
from utils.logging_setup import setup_logging

# Global constants
APP_NAME = "FindingExcellence"
VERSION = "1.0.0-mac"
PLATFORM = platform.system()

def setup_mac_environment():
    """
    Set up Mac-specific environment variables and paths.
    """
    # Set up Mac-specific environment
    if PLATFORM == "Darwin":
        # Ensure proper font rendering on Mac
        os.environ["TK_SILENCE_DEPRECATION"] = "1"
        
        # Set up proper app bundle behavior
        if hasattr(sys, 'frozen') and sys.frozen:
            # Running as a bundle, set up proper paths
            bundle_dir = os.path.dirname(sys.executable)
            os.chdir(bundle_dir)

def main():
    """
    Initialize and run the FindingExcellence application.
    """
    # Setup Mac environment
    setup_mac_environment()
    
    # Setup logging
    logger = setup_logging()
    logger.info(f"Starting {APP_NAME} v{VERSION} on {PLATFORM}")
    
    # Print environment info for debugging
    logger.info(f"Python version: {sys.version}")
    logger.info(f"Tkinter version: {tk.TkVersion}")
    logger.info(f"Current working directory: {os.getcwd()}")
    logger.info(f"Platform: {platform.platform()}")
    
    try:
        # Initialize Tkinter with Mac-specific settings
        logger.info("Initializing Tkinter...")
        root = tk.Tk()
        root.title(f"{APP_NAME} v{VERSION}")
        
        # Mac-specific window settings
        if PLATFORM == "Darwin":
            # Set up proper Mac window behavior
            root.tk.call('tk', 'scaling', 2.0)  # Handle Retina displays
            
            # Set Mac-specific window attributes
            try:
                root.tk.call('::tk::unsupported::MacWindowStyle', 'style', root._w, 'documentProc')
            except:
                pass  # Ignore if not available
        
        # Set window size optimized for Mac
        root.geometry("1000x750")
        
        # Center window on screen
        root.update_idletasks()
        width = root.winfo_width()
        height = root.winfo_height()
        x = (root.winfo_screenwidth() // 2) - (width // 2)
        y = (root.winfo_screenheight() // 2) - (height // 2)
        root.geometry(f"{width}x{height}+{x}+{y}")
        
        # Mac-specific window settings
        if PLATFORM == "Darwin":
            # Set minimum window size
            root.minsize(800, 600)
            
            # Enable full screen support
            root.tk.call('tk', 'scaling', 1.0)
        
        try:
            # Initialize the application
            logger.info("Creating application instance...")
            app = ExcelFinderApp(root)
            
            # Mac-specific menu setup
            if PLATFORM == "Darwin":
                # Set up Mac-style menu bar
                menubar = tk.Menu(root)
                root.config(menu=menubar)
                
                # App menu
                app_menu = tk.Menu(menubar, tearoff=0)
                menubar.add_cascade(label="FindingExcellence", menu=app_menu)
                app_menu.add_command(label=f"About {APP_NAME}", command=lambda: app.show_about())
                app_menu.add_separator()
                app_menu.add_command(label="Quit", command=root.quit, accelerator="Cmd+Q")
                
                # Bind Cmd+Q to quit
                root.bind('<Command-q>', lambda e: root.quit())
                
                # File menu
                file_menu = tk.Menu(menubar, tearoff=0)
                menubar.add_cascade(label="File", menu=file_menu)
                file_menu.add_command(label="New Search", command=lambda: app.clear_search(), accelerator="Cmd+N")
                file_menu.add_separator()
                file_menu.add_command(label="Export Results", command=lambda: app.export_results(), accelerator="Cmd+E")
                
                # Edit menu
                edit_menu = tk.Menu(menubar, tearoff=0)
                menubar.add_cascade(label="Edit", menu=edit_menu)
                edit_menu.add_command(label="Copy", command=lambda: app.copy_selection(), accelerator="Cmd+C")
                edit_menu.add_command(label="Select All", command=lambda: app.select_all(), accelerator="Cmd+A")
                
                # View menu
                view_menu = tk.Menu(menubar, tearoff=0)
                menubar.add_cascade(label="View", menu=view_menu)
                view_menu.add_command(label="Refresh", command=lambda: app.refresh_view(), accelerator="Cmd+R")
                
                # Bind keyboard shortcuts
                root.bind('<Command-n>', lambda e: app.clear_search())
                root.bind('<Command-e>', lambda e: app.export_results())
                root.bind('<Command-c>', lambda e: app.copy_selection())
                root.bind('<Command-a>', lambda e: app.select_all())
                root.bind('<Command-r>', lambda e: app.refresh_view())
            
            # Start the main loop
            logger.info("Starting main event loop...")
            root.mainloop()
            
        except Exception as e:
            error_msg = f"Application initialization failed: {e}"
            logger.error(error_msg)
            logger.error(traceback.format_exc())
            messagebox.showerror(
                "Application Error",
                f"{error_msg}\\n\\nPlease check the log file: {os.path.abspath('finding_excellence.log')}"
            )
            raise
            
    except Exception as e:
        logger.error(f"Unhandled exception: {e}")
        logger.error(traceback.format_exc())
        messagebox.showerror(
            "Fatal Error",
            f"A fatal error occurred: {e}\\n\\nPlease check the log file for details."
        )
        raise
    
    finally:
        logger.info(f"{APP_NAME} shutting down.")

if __name__ == "__main__":
    main()
