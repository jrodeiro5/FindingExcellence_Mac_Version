"""
Dialog boxes for the FindingExcellence application (Mac Version).

This module defines various dialog boxes used throughout the application,
such as the calendar date selector and content search results,
optimized for Mac OS with native styling and behaviors.
"""

import tkinter as tk
from tkinter import ttk
from tkcalendar import Calendar
import os
import platform

class CalendarDialog:
    """
    Dialog for selecting dates from a calendar widget with Mac-specific styling.
    """
    
    def __init__(self, parent, string_var):
        """
        Initialize the calendar dialog.
        
        Args:
            parent: Parent window
            string_var: StringVar to store the selected date
        """
        self.parent = parent
        self.string_var = string_var
        self.result = None
        self.platform = platform.system()
        
        # Create dialog window
        self.top = tk.Toplevel(parent)
        self.top.title("Select Date")
        self.top.grab_set()  # Make dialog modal
        self.top.resizable(False, False)  # Prevent resizing
        
        # Mac-specific window styling
        if self.platform == "Darwin":
            try:
                # Set Mac-specific window attributes
                self.top.tk.call('tk::unsupported::MacWindowStyle', 'style', self.top._w, 'moveableModal')
            except:
                pass  # Ignore if not available
        
        # Position window relative to parent
        self.top.geometry(f"+{parent.winfo_rootx()+50}+{parent.winfo_rooty()+50}")
        
        # Create calendar widget with Mac-optimized styling
        calendar_style = {}
        if self.platform == "Darwin":
            calendar_style = {
                'background': '#f0f0f0',
                'foreground': '#000000',
                'borderwidth': 1,
                'font': ('SF Pro Text', 12)
            }
        
        self.cal = Calendar(self.top, selectmode='day', date_pattern='yyyy-mm-dd', **calendar_style)
        self.cal.pack(padx=15, pady=15)
        
        # Buttons with Mac-specific styling
        button_frame = ttk.Frame(self.top)
        button_frame.pack(fill=tk.X, padx=15, pady=15)
        
        # Mac convention: Cancel on left, OK on right
        cancel_btn = ttk.Button(button_frame, text="Cancel", command=self.top.destroy)
        cancel_btn.pack(side=tk.LEFT)
        
        select_btn = ttk.Button(button_frame, text="Select", command=self._select_date)
        select_btn.pack(side=tk.RIGHT)
        
        # Mac-specific: Make Select button default
        if self.platform == "Darwin":
            select_btn.focus_set()
            
        # Bind Enter key to select
        self.top.bind('<Return>', lambda e: self._select_date())
        self.top.bind('<Escape>', lambda e: self.top.destroy())
    
    def _select_date(self):
        """
        Set the selected date and close the dialog.
        """
        date_selected = self.cal.get_date()  # Format yyyy-mm-dd
        self.string_var.set(date_selected)
        self.result = date_selected
        self.top.destroy()

class ContentResultsDialog:
    """
    Dialog for displaying content search results with Mac-specific optimizations.
    """
    
    def __init__(self, parent, results_map, export_callback=None):
        """
        Initialize the content results dialog.
        
        Args:
            parent: Parent window
            results_map: Dictionary mapping file paths to search results
            export_callback: Function to call when exporting results
        """
        self.parent = parent
        self.results_map = results_map
        self.export_callback = export_callback
        self.platform = platform.system()
        
        # Create dialog window
        self.window = tk.Toplevel(parent)
        self.window.title("Content Search Results")
        
        # Mac-specific window sizing and positioning
        if self.platform == "Darwin":
            self.window.geometry("1000x750")
            # Center on screen
            self.window.update_idletasks()
            x = (self.window.winfo_screenwidth() // 2) - (1000 // 2)
            y = (self.window.winfo_screenheight() // 2) - (750 // 2)
            self.window.geometry(f"1000x750+{x}+{y}")
        else:
            self.window.geometry("900x700")
        
        self.window.transient(parent)  # Keep on top of main window
        self.window.grab_set()  # Modal behavior
        
        # Mac-specific window styling
        if self.platform == "Darwin":
            try:
                self.window.tk.call('tk::unsupported::MacWindowStyle', 'style', self.window._w, 'documentProc')
            except:
                pass
        
        self._create_widgets()
    
    def _create_widgets(self):
        """
        Create the dialog widgets.
        """
        # Top bar with buttons
        top_bar = ttk.Frame(self.window)
        top_bar.pack(fill=tk.X, padx=15, pady=10)
        
        # Title label
        title_font = ('SF Pro Display', 16, 'bold') if self.platform == "Darwin" else ('Arial', 14, 'bold')
        title_label = ttk.Label(top_bar, text="Content Search Results", font=title_font)
        title_label.pack(side=tk.LEFT)
        
        # Button frame
        button_frame = ttk.Frame(top_bar)
        button_frame.pack(side=tk.RIGHT)
        
        # Export button
        if self.export_callback:
            export_btn = ttk.Button(
                button_frame, 
                text="Export Results",
                command=lambda: self.export_callback(self.results_map, self.window)
            )
            export_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Close button
        close_btn = ttk.Button(button_frame, text="Close", command=self.window.destroy)
        close_btn.pack(side=tk.LEFT)
        
        # Text widget for displaying results
        text_frame = ttk.Frame(self.window, padding="10")
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        # Use Mac-specific font if available
        if self.platform == "Darwin":
            text_font = ('SF Mono', 11)
        else:
            text_font = ('Courier New', 9)
        
        self.text_widget = tk.Text(
            text_frame, 
            wrap=tk.WORD, 
            width=100, 
            height=35, 
            font=text_font,
            padx=10,
            pady=10
        )
        
        # Scrollbars
        v_scroll = ttk.Scrollbar(text_frame, orient=tk.VERTICAL, command=self.text_widget.yview)
        h_scroll = ttk.Scrollbar(text_frame, orient=tk.HORIZONTAL, command=self.text_widget.xview)
        self.text_widget.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        
        v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Configure text tags for styling
        self._configure_text_tags()
        
        # Insert results content
        self._display_results()
        
        # Make text widget read-only
        self.text_widget.configure(state=tk.DISABLED)
        
        # Mac-specific: Add keyboard shortcuts
        if self.platform == "Darwin":
            self.window.bind('<Command-w>', lambda e: self.window.destroy())
            self.window.bind('<Command-a>', lambda e: self._select_all_text())
            self.window.bind('<Command-c>', lambda e: self._copy_text())
    
    def _configure_text_tags(self):
        """
        Configure text tags for styling the results display.
        """
        try:
            # Mac-specific fonts if available
            if self.platform == "Darwin":
                header_font = ('SF Pro Display', 13, 'bold')
                path_font = ('SF Pro Text', 11, 'italic')
                keyword_font = ('SF Mono', 11, 'bold')
                content_font = ('SF Mono', 11)
                summary_font = ('SF Pro Display', 12, 'bold')
            else:
                header_font = ('Helvetica', 11, 'bold')
                path_font = ('Helvetica', 9, 'italic')
                keyword_font = ('Courier New', 9, 'bold')
                content_font = ('Courier New', 9)
                summary_font = ('Helvetica', 10, 'bold')
            
            # Configure text styles
            self.text_widget.tag_configure("file_header_bold", font=header_font)
            self.text_widget.tag_configure("file_path_italic", font=path_font, foreground="gray40")
            self.text_widget.tag_configure("keyword_bold", font=keyword_font, foreground="blue")
            self.text_widget.tag_configure("sheet_italic", font=content_font, foreground="purple")
            self.text_widget.tag_configure("cell_bold", font=keyword_font, foreground="darkgreen")
            self.text_widget.tag_configure("value_text", font=content_font)
            self.text_widget.tag_configure("bullet_point", font=content_font)
            self.text_widget.tag_configure("separator", foreground="gray70")
            self.text_widget.tag_configure("summary_bold", font=summary_font, foreground="darkblue")
            self.text_widget.tag_configure("error_text_red", foreground="red", font=keyword_font)
        except Exception as e:
            import logging
            logging.error(f"Error configuring text tags: {e}")
            # Fallback to basic tags if there's an error
            self.text_widget.tag_configure("file_header_bold", font=('Helvetica', 10, 'bold'))
            self.text_widget.tag_configure("error_text_red", foreground="red")
    
    def _display_results(self):
        """
        Display search results in the text widget.
        """
        try:
            if not self.results_map:
                self.text_widget.insert(tk.END, "No matches found or search was cancelled before finding results.")
                return
                
            total_matches_count = 0
            files_with_matches = 0
            
            # Process each file's results
            for file_path, findings in self.results_map.items():
                try:
                    # Mac-specific: Convert paths to display format
                    display_path = file_path
                    if self.platform == "Darwin":
                        display_path = file_path.replace(os.path.expanduser("~"), "~")
                    
                    # Check for error entry
                    if len(findings) == 1 and 'error' in findings[0]:
                        self.text_widget.insert(tk.END, f"File: {os.path.basename(file_path)}\n", "file_header_bold")
                        self.text_widget.insert(tk.END, f"Path: {display_path}\n", "file_path_italic")
                        self.text_widget.insert(tk.END, f"  ERROR: {findings[0]['error']}\n\n", "error_text_red")
                        continue

                    # Process files with findings
                    if findings:  # Ensure there are actual findings
                        files_with_matches += 1
                        self.text_widget.insert(tk.END, f"File: {os.path.basename(file_path)}\n", "file_header_bold")
                        self.text_widget.insert(tk.END, f"Path: {display_path}\n\n", "file_path_italic")
                        
                        # Display each finding
                        for finding in findings:
                            total_matches_count += 1
                            self.text_widget.insert(tk.END, f"  • Keyword '", "bullet_point")
                            self.text_widget.insert(tk.END, f"{finding['keyword']}", "keyword_bold")
                            self.text_widget.insert(tk.END, f"' found in Sheet '", "bullet_point")
                            self.text_widget.insert(tk.END, f"{finding['sheet']}", "sheet_italic")
                            self.text_widget.insert(tk.END, f"', Cell ", "bullet_point")
                            self.text_widget.insert(tk.END, f"{finding['cell']}\n", "cell_bold")
                            
                            # Truncate long values
                            display_value = finding['value']
                            if len(display_value) > 200:
                                display_value = display_value[:200] + "..."
                            self.text_widget.insert(tk.END, f"    Value: {display_value}\n\n", "value_text")
                        
                        self.text_widget.insert(tk.END, "─" * 100 + "\n\n", "separator")
                except Exception as e:
                    import logging
                    logging.error(f"Error displaying results for file {file_path}: {e}")
                    self.text_widget.insert(tk.END, f"Error displaying results for {file_path}: {e}\n\n", "error_text_red")
            
            # Add summary at the top with manual spacing
            summary = f"Found {total_matches_count} matches in {files_with_matches} files (out of {len(self.results_map)} processed files that had findings).\n\n\n"  # Extra newline for spacing
            self.text_widget.insert("1.0", summary, "summary_bold")
        except Exception as e:
            import logging
            logging.error(f"Error displaying results: {e}")
            self.text_widget.insert(tk.END, f"Error displaying results: {e}\n", "error_text_red")
    
    def _select_all_text(self):
        """
        Select all text in the text widget (Mac shortcut support).
        """
        self.text_widget.tag_add(tk.SEL, "1.0", tk.END)
        self.text_widget.mark_set(tk.INSERT, "1.0")
        self.text_widget.see(tk.INSERT)
    
    def _copy_text(self):
        """
        Copy selected text to clipboard (Mac shortcut support).
        """
        try:
            selected_text = self.text_widget.selection_get()
            self.window.clipboard_clear()
            self.window.clipboard_append(selected_text)
        except tk.TclError:
            # No text selected, copy all
            all_text = self.text_widget.get("1.0", tk.END)
            self.window.clipboard_clear()
            self.window.clipboard_append(all_text)
