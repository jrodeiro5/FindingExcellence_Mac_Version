"""
Keyboard shortcuts handling for the FindingExcellence application (Mac Version).

This module sets up and handles keyboard shortcuts for the application,
optimized for Mac OS with Command key bindings and native behaviors.
"""

import tkinter as tk
from tkinter import ttk
import platform

class KeyboardShortcutsManager:
    """
    Manages keyboard shortcuts for the application with Mac optimizations.
    """
    
    def __init__(self, root, app):
        """
        Initialize the keyboard shortcuts manager.
        
        Args:
            root: The Tkinter root window
            app: The main application instance
        """
        self.root = root
        self.app = app
        self.platform = platform.system()
        
        # Set up keyboard shortcuts
        self._setup_shortcuts()
    
    def _setup_shortcuts(self):
        """
        Set up all keyboard shortcuts with Mac-specific bindings.
        """
        # Determine the modifier key based on platform
        if self.platform == "Darwin":
            modifier = "Command"
        else:
            modifier = "Control"
        
        # Safe setup - checking if attributes exist before binding
        # Search (Cmd+Enter on Mac, Ctrl+Enter on others)
        if hasattr(self.app, 'search_panel'):
            self.root.bind(f'<{modifier}-Return>', lambda e: self._trigger_search())
            self.root.bind(f'<{modifier}-Enter>', lambda e: self._trigger_search())
        
        # Cancel (Escape)
        self.root.bind('<Escape>', lambda e: self._cancel_search())
        
        # Select All (Cmd+A on Mac, Ctrl+A on others)
        if hasattr(self.app, 'results_panel'):
            self.root.bind(f'<{modifier}-a>', lambda e: self._select_all())
        
        # Deselect All (Cmd+D on Mac, Ctrl+D on others)
        if hasattr(self.app, 'results_panel'):
            self.root.bind(f'<{modifier}-d>', lambda e: self._deselect_all())
        
        # Export (Cmd+E on Mac, Ctrl+E on others)
        if hasattr(self.app, 'results_panel'):
            self.root.bind(f'<{modifier}-e>', lambda e: self._export_results())
        
        # Open selected file (Cmd+O on Mac, Ctrl+O on others)
        if hasattr(self.app, 'results_panel'):
            self.root.bind(f'<{modifier}-o>', lambda e: self._open_selected())
        
        # Mac-specific: Reveal in Finder (Cmd+R)
        if self.platform == "Darwin" and hasattr(self.app, 'results_panel'):
            self.root.bind('<Command-r>', lambda e: self._reveal_in_finder())
        else:
            # Open containing folder (Ctrl+F on non-Mac)
            if hasattr(self.app, 'results_panel'):
                self.root.bind('<Control-f>', lambda e: self._open_folder())
        
        # Focus search field (Cmd+F on Mac, Ctrl+L on others)
        if self.platform == "Darwin":
            self.root.bind('<Command-f>', lambda e: self._focus_search())
        else:
            self.root.bind('<Control-l>', lambda e: self._focus_filter())
        
        # New search/Clear (Cmd+N on Mac, Ctrl+N on others)
        self.root.bind(f'<{modifier}-n>', lambda e: self._new_search())
        
        # Copy selection (Cmd+C on Mac, Ctrl+C on others)
        if hasattr(self.app, 'results_panel'):
            self.root.bind(f'<{modifier}-c>', lambda e: self._copy_selection())
        
        # Show keyboard shortcuts help (F1)
        self.root.bind('<F1>', lambda e: self.show_keyboard_shortcuts())
        
        # Mac-specific: Window management
        if self.platform == "Darwin":
            # Close window (Cmd+W)
            self.root.bind('<Command-w>', lambda e: self._close_window())
            # Quit application (Cmd+Q)
            self.root.bind('<Command-q>', lambda e: self._quit_application())
            # Minimize window (Cmd+M)
            self.root.bind('<Command-m>', lambda e: self._minimize_window())
    
    def _trigger_search(self):
        """Safely trigger a search operation."""
        if hasattr(self.app, 'search_panel') and hasattr(self.app.search_panel, '_search_by_filename'):
            if not getattr(self.app, 'filename_search_active', True):
                self.app.search_panel._search_by_filename()
    
    def _cancel_search(self):
        """Safely cancel current search."""
        if hasattr(self.app, 'cancel_current_search'):
            self.app.cancel_current_search()
    
    def _select_all(self):
        """Safely select all results."""
        if hasattr(self.app, 'results_panel') and hasattr(self.app.results_panel, 'select_all_results'):
            self.app.results_panel.select_all_results()
    
    def _deselect_all(self):
        """Safely deselect all results."""
        if hasattr(self.app, 'results_panel') and hasattr(self.app.results_panel, 'deselect_all_results'):
            self.app.results_panel.deselect_all_results()
    
    def _export_results(self):
        """Safely export results."""
        if hasattr(self.app, 'results_panel') and hasattr(self.app.results_panel, '_export_filename_results'):
            self.app.results_panel._export_filename_results()
    
    def _open_selected(self):
        """Safely open selected file."""
        if hasattr(self.app, 'results_panel') and hasattr(self.app.results_panel, '_open_selected_file'):
            self.app.results_panel._open_selected_file()
    
    def _reveal_in_finder(self):
        """Safely reveal in Finder (Mac-specific)."""
        if hasattr(self.app, 'results_panel') and hasattr(self.app.results_panel, '_reveal_in_finder'):
            self.app.results_panel._reveal_in_finder()
    
    def _open_folder(self):
        """Safely open containing folder."""
        if hasattr(self.app, 'results_panel') and hasattr(self.app.results_panel, '_open_containing_folder'):
            self.app.results_panel._open_containing_folder()
    
    def _focus_search(self):
        """Focus on the main search field."""
        if hasattr(self.app, 'search_panel') and hasattr(self.app.search_panel, 'focus_search_field'):
            self.app.search_panel.focus_search_field()
    
    def _focus_filter(self):
        """Safely focus on quick filter if available."""
        # First try to access the filter in results panel
        if hasattr(self.app, 'results_panel'):
            for widget in self.app.results_panel.results_frame.winfo_children():
                if isinstance(widget, ttk.Frame):
                    for child in widget.winfo_children():
                        if isinstance(child, ttk.Entry):
                            child.focus_set()
                            return
    
    def _new_search(self):
        """Start a new search (clear current search)."""
        if hasattr(self.app, 'clear_search'):
            self.app.clear_search()
    
    def _copy_selection(self):
        """Copy selected items to clipboard."""
        if hasattr(self.app, 'results_panel') and hasattr(self.app.results_panel, '_copy_selection'):
            self.app.results_panel._copy_selection()
    
    def _close_window(self):
        """Close the window (Mac-specific)."""
        if hasattr(self.app, 'on_closing'):
            self.app.on_closing()
        else:
            self.root.destroy()
    
    def _quit_application(self):
        """Quit the application (Mac-specific)."""
        self.root.quit()
    
    def _minimize_window(self):
        """Minimize the window (Mac-specific)."""
        self.root.iconify()
    
    def show_keyboard_shortcuts(self):
        """
        Display a dialog with keyboard shortcuts information.
        """
        # Define shortcuts based on platform
        if self.platform == "Darwin":
            shortcuts = {
                "⌘+Enter": "Start search",
                "Escape": "Cancel current search",
                "⌘+A": "Select all results",
                "⌘+D": "Deselect all results",
                "⌘+E": "Export results",
                "⌘+O": "Open selected file",
                "⌘+R": "Reveal in Finder",
                "⌘+F": "Focus search field",
                "⌘+N": "New search",
                "⌘+C": "Copy selection",
                "⌘+W": "Close window",
                "⌘+Q": "Quit application",
                "⌘+M": "Minimize window",
                "F1": "Show this help"
            }
        else:
            shortcuts = {
                "Ctrl+Enter": "Start search",
                "Escape": "Cancel current search",
                "Ctrl+A": "Select all results",
                "Ctrl+D": "Deselect all results",
                "Ctrl+E": "Export results",
                "Ctrl+O": "Open selected file",
                "Ctrl+F": "Open containing folder",
                "Ctrl+L": "Focus quick filter",
                "Ctrl+N": "New search",
                "Ctrl+C": "Copy selection",
                "F1": "Show this help"
            }
        
        # Create dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Keyboard Shortcuts")
        
        # Mac-specific window styling
        if self.platform == "Darwin":
            dialog.geometry("450x400")
            try:
                dialog.tk.call('tk::unsupported::MacWindowStyle', 'style', dialog._w, 'documentProc')
            except:
                pass
        else:
            dialog.geometry("400x350")
        
        dialog.transient(self.root)  # Stay on top of main window
        dialog.grab_set()  # Modal dialog
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        # Add shortcuts list
        frame = ttk.Frame(dialog, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Title with Mac-specific font
        title_font = ('SF Pro Display', 16, 'bold') if self.platform == "Darwin" else ('Helvetica', 12, 'bold')
        ttk.Label(frame, text="Keyboard Shortcuts", font=title_font).pack(pady=(0, 15))
        
        # Create a frame for the shortcuts list with scrollbar
        list_frame = ttk.Frame(frame)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        # Canvas and scrollbar for scrolling
        canvas = tk.Canvas(list_frame, highlightthickness=0)
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Add column headers
        header_font = ('SF Pro Text', 12, 'bold') if self.platform == "Darwin" else ('Helvetica', 10, 'bold')
        content_font = ('SF Mono', 11) if self.platform == "Darwin" else ('Courier New', 9)
        
        ttk.Label(scrollable_frame, text="Shortcut", font=header_font).grid(row=0, column=0, sticky=tk.W, padx=10, pady=5)
        ttk.Label(scrollable_frame, text="Action", font=header_font).grid(row=0, column=1, sticky=tk.W, padx=10, pady=5)
        
        # Add separator
        ttk.Separator(scrollable_frame, orient=tk.HORIZONTAL).grid(row=1, column=0, columnspan=2, sticky=tk.EW, pady=5, padx=10)
        
        # Add shortcuts
        for i, (shortcut, description) in enumerate(shortcuts.items(), start=2):
            ttk.Label(scrollable_frame, text=shortcut, font=content_font).grid(row=i, column=0, sticky=tk.W, padx=10, pady=3)
            ttk.Label(scrollable_frame, text=description, font=('SF Pro Text', 11) if self.platform == "Darwin" else ('Helvetica', 9)).grid(row=i, column=1, sticky=tk.W, padx=10, pady=3)
        
        # Pack canvas and scrollbar
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Close button
        close_btn = ttk.Button(frame, text="Close", command=dialog.destroy)
        close_btn.pack(pady=(15, 0))
        
        # Mac-specific: Make close button default and bind escape
        if self.platform == "Darwin":
            close_btn.focus_set()
        
        dialog.bind('<Escape>', lambda e: dialog.destroy())
        dialog.bind('<Return>', lambda e: dialog.destroy())
