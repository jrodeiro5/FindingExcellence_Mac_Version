"""
Main window module (Mac Version).

This module contains the main application window with Mac-specific UI optimizations.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import os
import platform
import logging
from core.config_manager import ConfigManager
from utils.export import ExportManager

class ExcelFinderApp:
    """
    Main application window with Mac-specific optimizations.
    """
    
    def __init__(self, root):
        """
        Initialize the main application window.
        
        Args:
            root: Tkinter root window
        """
        self.root = root
        self.platform = platform.system()
        self.config = ConfigManager()
        self.logger = logging.getLogger('finding_excellence')
        
        # Initialize variables
        self.current_results = []
        self.current_content_results = {}
        
        # Setup the UI
        self.setup_ui()
        
        # Load saved configuration
        self.load_window_config()
        
        # Mac-specific setup
        if self.platform == "Darwin":
            self.setup_mac_specific()
    
    def setup_ui(self):
        """
        Set up the main user interface.
        """
        # Configure the main window
        self.root.title("FindingExcellence - Mac Version")
        self.root.minsize(800, 600)
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="FindingExcellence - Mac Version", 
                               font=('SF Pro Display', 18, 'bold') if self.platform == "Darwin" else ('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, pady=(0, 10), sticky=tk.W)
        
        # Search frame
        search_frame = ttk.LabelFrame(main_frame, text="Search Configuration", padding="10")
        search_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        search_frame.columnconfigure(1, weight=1)
        
        # Search paths
        ttk.Label(search_frame, text="Search Paths:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        paths_frame = ttk.Frame(search_frame)
        paths_frame.grid(row=0, column=1, sticky=(tk.W, tk.E), pady=(0, 5))
        paths_frame.columnconfigure(0, weight=1)
        
        self.paths_var = tk.StringVar()
        default_paths = self.config.get_search_paths()
        self.paths_var.set("; ".join(default_paths))
        
        paths_entry = ttk.Entry(paths_frame, textvariable=self.paths_var, width=50)
        paths_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        
        browse_button = ttk.Button(paths_frame, text="Browse...", command=self.browse_paths)
        browse_button.grid(row=0, column=1)
        
        # Search keywords
        ttk.Label(search_frame, text="Keywords:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
        self.keywords_var = tk.StringVar()
        keywords_entry = ttk.Entry(search_frame, textvariable=self.keywords_var, width=50)
        keywords_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), pady=(5, 0))
        
        # Options frame
        options_frame = ttk.Frame(search_frame)
        options_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.case_sensitive_var = tk.BooleanVar()
        case_check = ttk.Checkbutton(options_frame, text="Case Sensitive", variable=self.case_sensitive_var)
        case_check.grid(row=0, column=0, sticky=tk.W)
        
        self.filename_only_var = tk.BooleanVar(value=True)
        filename_check = ttk.Checkbutton(options_frame, text="Filename Only", variable=self.filename_only_var)
        filename_check.grid(row=0, column=1, sticky=tk.W, padx=(20, 0))
        
        # Search button
        search_button = ttk.Button(search_frame, text="Search", command=self.perform_search)
        search_button.grid(row=3, column=0, columnspan=2, pady=(10, 0))
        
        # Results frame
        results_frame = ttk.LabelFrame(main_frame, text="Results", padding="10")
        results_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Results treeview
        self.results_tree = ttk.Treeview(results_frame, columns=("name", "path", "modified"), show="headings")
        self.results_tree.heading("name", text="File Name")
        self.results_tree.heading("path", text="Path")
        self.results_tree.heading("modified", text="Modified")
        
        # Configure column widths
        self.results_tree.column("name", width=200)
        self.results_tree.column("path", width=400)
        self.results_tree.column("modified", width=150)
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.results_tree.yview)
        h_scrollbar = ttk.Scrollbar(results_frame, orient=tk.HORIZONTAL, command=self.results_tree.xview)
        
        self.results_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid the treeview and scrollbars
        self.results_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Context menu
        self.setup_context_menu()
    
    def setup_mac_specific(self):
        """
        Set up Mac-specific UI elements and behaviors.
        """
        # Mac-specific window properties
        try:
            self.root.tk.call('tk', 'scaling', 1.0)
        except:
            pass
        
        # Set up Mac-style close behavior
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Mac-specific key bindings
        self.root.bind('<Command-w>', lambda e: self.on_closing())
        self.root.bind('<Command-q>', lambda e: self.root.quit())
        self.root.bind('<Command-n>', lambda e: self.clear_search())
        self.root.bind('<Command-f>', lambda e: self.focus_search())
    
    def setup_context_menu(self):
        """
        Set up context menu for the results tree.
        """
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="Open File", command=self.open_file)
        self.context_menu.add_command(label="Reveal in Finder" if self.platform == "Darwin" else "Open Folder", 
                                     command=self.reveal_in_finder)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="Copy Path", command=self.copy_path)
        self.context_menu.add_separator()
        self.context_menu.add_command(label="Export Results", command=self.export_results)
        
        # Bind right-click to context menu
        self.results_tree.bind("<Button-2>" if self.platform == "Darwin" else "<Button-3>", self.show_context_menu)
    
    def browse_paths(self):
        """
        Browse for search paths.
        """
        if self.platform == "Darwin":
            # Mac-specific: Use native file dialog
            folder = filedialog.askdirectory(title="Select Search Folder", 
                                           initialdir=os.path.expanduser("~"))
        else:
            folder = filedialog.askdirectory(title="Select Search Folder")
        
        if folder:
            current_paths = self.paths_var.get()
            if current_paths:
                self.paths_var.set(f"{current_paths}; {folder}")
            else:
                self.paths_var.set(folder)
    
    def perform_search(self):
        """
        Perform the search operation.
        """
        # Clear previous results
        self.clear_results()
        
        # Get search parameters
        paths = [p.strip() for p in self.paths_var.get().split(";") if p.strip()]
        keywords = [k.strip() for k in self.keywords_var.get().split() if k.strip()]
        
        if not paths:
            messagebox.showerror("Error", "Please specify at least one search path.")
            return
        
        if not keywords:
            messagebox.showerror("Error", "Please specify at least one keyword.")
            return
        
        # Update status
        self.status_var.set("Searching...")
        self.root.update()
        
        try:
            # Import and use the search functionality
            from core.file_search import FileSearch
            
            file_search = FileSearch()
            results = file_search.search_by_filename(
                paths, 
                keywords, 
                case_sensitive=self.case_sensitive_var.get()
            )
            
            # Display results
            self.display_results(results)
            
            # Update status
            self.status_var.set(f"Found {len(results)} files")
            
        except Exception as e:
            self.logger.error(f"Search error: {e}", exc_info=True)
            messagebox.showerror("Search Error", f"An error occurred during search: {str(e)}")
            self.status_var.set("Search failed")
    
    def display_results(self, results):
        """
        Display search results in the tree view.
        
        Args:
            results: List of search results
        """
        self.current_results = results
        
        for filename, filepath, modified in results:
            # Mac-specific: Show tilde path for user directory
            if self.platform == "Darwin":
                display_path = filepath.replace(os.path.expanduser("~"), "~")
            else:
                display_path = filepath
            
            self.results_tree.insert("", tk.END, values=(filename, display_path, modified))
    
    def clear_results(self):
        """
        Clear the results tree.
        """
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        self.current_results = []
    
    def clear_search(self):
        """
        Clear the search form and results.
        """
        self.keywords_var.set("")
        self.clear_results()
        self.status_var.set("Ready")
    
    def focus_search(self):
        """
        Focus on the search keywords field.
        """
        # Find the keywords entry widget and focus it
        for widget in self.root.winfo_children():
            if hasattr(widget, 'winfo_children'):
                for child in widget.winfo_children():
                    if isinstance(child, ttk.Entry) and child.cget('textvariable') == str(self.keywords_var):
                        child.focus()
                        return
    
    def show_context_menu(self, event):
        """
        Show context menu for results tree.
        """
        item = self.results_tree.selection()
        if item:
            self.context_menu.post(event.x_root, event.y_root)
    
    def open_file(self):
        """
        Open the selected file.
        """
        selection = self.results_tree.selection()
        if selection:
            item = selection[0]
            values = self.results_tree.item(item, "values")
            if values:
                filepath = values[1]
                # Expand tilde path
                if filepath.startswith("~"):
                    filepath = os.path.expanduser(filepath)
                
                if self.platform == "Darwin":
                    os.system(f'open "{filepath}"')
                else:
                    os.system(f'xdg-open "{filepath}"')
    
    def reveal_in_finder(self):
        """
        Reveal the selected file in Finder (Mac) or file manager.
        """
        selection = self.results_tree.selection()
        if selection:
            item = selection[0]
            values = self.results_tree.item(item, "values")
            if values:
                filepath = values[1]
                # Expand tilde path
                if filepath.startswith("~"):
                    filepath = os.path.expanduser(filepath)
                
                if self.platform == "Darwin":
                    os.system(f'open -R "{filepath}"')
                else:
                    folder = os.path.dirname(filepath)
                    os.system(f'xdg-open "{folder}"')
    
    def copy_path(self):
        """
        Copy the file path to clipboard.
        """
        selection = self.results_tree.selection()
        if selection:
            item = selection[0]
            values = self.results_tree.item(item, "values")
            if values:
                filepath = values[1]
                # Expand tilde path
                if filepath.startswith("~"):
                    filepath = os.path.expanduser(filepath)
                
                self.root.clipboard_clear()
                self.root.clipboard_append(filepath)
                messagebox.showinfo("Copied", "File path copied to clipboard")
    
    def export_results(self):
        """
        Export search results to a file.
        """
        if not self.current_results:
            messagebox.showwarning("No Results", "No results to export.")
            return
        
        # Ask for file location
        default_path = ExportManager.get_default_export_path()
        filename = filedialog.asksaveasfilename(
            title="Export Results",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("Text files", "*.txt")],
            initialdir=default_path
        )
        
        if filename:
            try:
                ExportManager.export_filename_results(self.current_results, filename)
                messagebox.showinfo("Export Complete", f"Results exported to {filename}")
            except Exception as e:
                messagebox.showerror("Export Error", f"Failed to export results: {str(e)}")
    
    def show_about(self):
        """
        Show about dialog.
        """
        about_text = """FindingExcellence - Mac Version
        
A powerful tool for finding and searching Excel files on Mac OS.

Features:
• Search Excel files by filename
• Search within Excel file contents
• Native Mac interface
• Export results to CSV or text files

Version: 1.0.0-mac
Platform: macOS"""
        
        messagebox.showinfo("About FindingExcellence", about_text)
    
    def copy_selection(self):
        """
        Copy selected items to clipboard.
        """
        selection = self.results_tree.selection()
        if selection:
            text = []
            for item in selection:
                values = self.results_tree.item(item, "values")
                text.append("\t".join(values))
            
            self.root.clipboard_clear()
            self.root.clipboard_append("\n".join(text))
    
    def select_all(self):
        """
        Select all items in the results tree.
        """
        children = self.results_tree.get_children()
        self.results_tree.selection_set(children)
    
    def refresh_view(self):
        """
        Refresh the current view.
        """
        self.perform_search()
    
    def load_window_config(self):
        """
        Load window configuration from settings.
        """
        geometry = self.config.get("window_geometry", "1000x750")
        self.root.geometry(geometry)
        
        # Load other settings
        self.case_sensitive_var.set(self.config.get("case_sensitive", False))
    
    def save_window_config(self):
        """
        Save window configuration to settings.
        """
        self.config.set("window_geometry", self.root.geometry())
        self.config.set("case_sensitive", self.case_sensitive_var.get())
        self.config.save_config()
    
    def on_closing(self):
        """
        Handle window closing event.
        """
        self.save_window_config()
        self.root.destroy()
