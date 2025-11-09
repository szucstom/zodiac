import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import requests
from PIL import Image, ImageTk, ImageEnhance, ImageFilter
from io import BytesIO
import re
from openpyxl import load_workbook, Workbook
import os
import json
import unicodedata
from bs4 import BeautifulSoup
import threading
import time
from urllib.parse import quote_plus
import pytesseract

class ModernButton(tk.Button):
    def __init__(self, master=None, **kwargs):
        super().__init__(master, **kwargs)
        self.configure_colors()
        self.bind('<Enter>', self.on_enter)
        self.bind('<Leave>', self.on_leave)

    def configure_colors(self):
        is_dark = self.master.winfo_toplevel().dark_mode if hasattr(self.master.winfo_toplevel(), 'dark_mode') else False
        if is_dark:
            self.config(
                bg='#1976D2',
                fg='white',
                font=('Segoe UI', 9),
                relief=tk.FLAT,
                activebackground='#2196F3',
                activeforeground='white',
                padx=15,
                pady=5,
                cursor='hand2'
            )
        else:
            self.config(
                bg='#2196F3',
                fg='white',
                font=('Segoe UI', 9),
                relief=tk.FLAT,
                activebackground='#1976D2',
                activeforeground='white',
                padx=15,
                pady=5,
                cursor='hand2'
            )

    def on_enter(self, e):
        is_dark = self.master.winfo_toplevel().dark_mode if hasattr(self.master.winfo_toplevel(), 'dark_mode') else False
        self.config(bg='#2196F3' if is_dark else '#1976D2')

    def on_leave(self, e):
        is_dark = self.master.winfo_toplevel().dark_mode if hasattr(self.master.winfo_toplevel(), 'dark_mode') else False
        self.config(bg='#1976D2' if is_dark else '#2196F3')

class Library:
    def __init__(self, root):
        self.root = root
        self.root.title("Könyvtár")
        self.root.geometry("800x600")
        self.root.resizable(False, False)
        
        # Theme state
        self.root.dark_mode = False
        self.colors = self.get_theme_colors()
        
        self.root.configure(bg=self.colors['bg'])

        # Initialize book data
        self.current_book_data = None
        self.excel_file = "Könyvtár.xlsx"

        # Configure styles
        self.setup_styles()

        # Create main frames with modern styling
        self.left_frame = tk.Frame(root, width=200, height=600, bg=self.colors['frame_bg'],
                                 highlightbackground=self.colors['border'],
                                 highlightthickness=1)
        self.left_frame.pack(side=tk.LEFT, padx=5, pady=5)
        self.left_frame.pack_propagate(False)

        self.right_frame = tk.Frame(root, width=480, height=600, bg=self.colors['frame_bg'],
                                  highlightbackground=self.colors['border'],
                                  highlightthickness=1)
        self.right_frame.pack(side=tk.RIGHT, padx=5, pady=5, fill=tk.BOTH, expand=True)
        self.right_frame.pack_propagate(False)

        # Create theme toggle button
        self.create_theme_toggle()

        # Create search components
        self.create_search_widgets()
        self.create_right_search_widgets()

    def get_theme_colors(self):
        if self.root.dark_mode:
            return {
                'bg': '#121212',  # Dark background
                'frame_bg': '#1E1E1E',  # Slightly lighter dark
                'text': '#FFFFFF',  # White text
                'text_disabled': '#666666',  # Disabled text
                'border': '#333333',  # Dark border
                'entry_bg': '#2D2D2D',  # Entry background
                'entry_fg': '#FFFFFF',  # Entry text
                'tree_bg': '#252525',  # Slightly lighter than frame for contrast
                'tree_fg': '#FFFFFF',  # Tree text
                'tree_selected_bg': '#1976D2',  # Selected row
                'match_bg': '#1B5E20',  # Dark green for matches
                'header_bg': '#1976D2',  # Material Blue for header
                'header_hover': '#2196F3',  # Lighter blue for hover
                'header_fg': '#FFFFFF',  # Header text
                'alternate_row_bg': '#2A2A2A'  # Slightly lighter than tree_bg for alternate rows
            }
        else:
            return {
                'bg': '#F5F5F5',  # Light background
                'frame_bg': '#FFFFFF',  # White
                'text': '#212121',  # Dark text
                'text_disabled': '#9E9E9E',  # Disabled text
                'border': '#E0E0E0',  # Light border
                'entry_bg': '#F5F5F5',  # Entry background
                'entry_fg': '#212121',  # Entry text
                'tree_bg': '#F8F9FA',  # Very light gray for tree
                'tree_fg': '#000000',  # Tree text
                'tree_selected_bg': '#2196F3',  # Selected row
                'match_bg': '#C8E6C9',  # Light green for matches
                'header_bg': '#1976D2',  # Material Blue for header
                'header_hover': '#2196F3',  # Lighter blue for hover
                'header_fg': '#FFFFFF',  # Header text white for contrast
                'alternate_row_bg': '#FFFFFF'  # White for alternate rows
            }

    def create_theme_toggle(self):
        self.theme_button = ModernButton(self.left_frame, text="🌙 Sötét téma" if not self.root.dark_mode else "☀️ Világos téma",
                                       command=self.toggle_theme)
        self.theme_button.pack(pady=(5, 0))

    def toggle_theme(self):
        self.root.dark_mode = not self.root.dark_mode
        self.colors = self.get_theme_colors()
        
        # Update root background
        self.root.configure(bg=self.colors['bg'])
        
        # Update frames
        self.left_frame.configure(bg=self.colors['frame_bg'], highlightbackground=self.colors['border'])
        self.right_frame.configure(bg=self.colors['frame_bg'], highlightbackground=self.colors['border'])
        
        # Update theme button
        self.theme_button.configure(text="🌙 Sötét téma" if not self.root.dark_mode else "☀️ Világos téma")
        self.theme_button.configure_colors()
        
        # Update all widgets
        self.update_widget_colors(self.left_frame)
        self.update_widget_colors(self.right_frame)
        
        # Update styles
        self.setup_styles()

    def update_widget_colors(self, parent):
        for widget in parent.winfo_children():
            if isinstance(widget, tk.Frame):
                widget.configure(bg=self.colors['frame_bg'])
                self.update_widget_colors(widget)
            elif isinstance(widget, tk.Label):
                widget.configure(bg=self.colors['frame_bg'], fg=self.colors['text'])
            elif isinstance(widget, tk.Entry):
                widget.configure(bg=self.colors['entry_bg'], fg=self.colors['entry_fg'],
                               insertbackground=self.colors['text'])
            elif isinstance(widget, tk.Checkbutton):
                widget.configure(bg=self.colors['frame_bg'], fg=self.colors['text'],
                               activebackground=self.colors['frame_bg'],
                               selectcolor=self.colors['entry_bg'])
            elif isinstance(widget, ModernButton):
                widget.configure_colors()
            elif isinstance(widget, ttk.Treeview):
                self.setup_styles()

    def setup_styles(self):
        # Configure ttk styles
        self.style = ttk.Style()

        # Create custom style for the table
        self.style.element_create('Custom.Treeheading.border', 'from', 'default')
        self.style.layout('Custom.Treeview.Heading', [
            ('Custom.Treeheading.cell', {'sticky': 'nswe'}),
            ('Custom.Treeheading.border', {'sticky': 'nswe', 'children': [
                ('Custom.Treeheading.padding', {'sticky': 'nswe', 'children': [
                    ('Custom.Treeheading.image', {'side': 'right', 'sticky': ''}),
                    ('Custom.Treeheading.text', {'sticky': 'we'})
                ]})
            ]}),
        ])
        
        # Configure Treeview colors
        self.style.configure("Custom.Treeview",
                           background=self.colors['tree_bg'],
                           foreground=self.colors['tree_fg'],
                           fieldbackground=self.colors['tree_bg'],
                           rowheight=25,
                           font=('Segoe UI', 9))
        
        # Configure Treeview Heading with very visible style
        self.style.configure("Custom.Treeview.Heading",
                           background='#2196F3',
                           foreground='white',
                           relief="raised",
                           borderwidth=2,
                           font=('Segoe UI', 10, 'bold'))
        
        # Add hover effect to headers with fixed colors
        self.style.map("Custom.Treeview.Heading",
                      background=[('pressed', '#1976D2'),
                                ('active', '#42A5F5')],
                      foreground=[('pressed', 'white'),
                                ('active', 'white')])
        
        # Configure selection colors and alternate row colors
        self.style.map("Custom.Treeview",
                      background=[('selected', self.colors['tree_selected_bg']),
                                ('alternate', self.colors['alternate_row_bg'])],
                      foreground=[('selected', 'white')])

    def get_lighter_color(self, color):
        """Return a slightly lighter version of the given color"""
        # Convert hex to RGB
        rgb = tuple(int(color[i:i+2], 16) for i in (1, 3, 5))
        # Make it lighter
        lighter_rgb = tuple(min(255, int(c * 1.2)) for c in rgb)
        # Convert back to hex
        return f'#{lighter_rgb[0]:02x}{lighter_rgb[1]:02x}{lighter_rgb[2]:02x}'

    def normalize_text(self, text):
        """Normalize text by removing accents and converting to lowercase"""
        if not text:
            return ""
        # Normalize Unicode characters
        text = unicodedata.normalize('NFKD', text)
        # Remove diacritics
        text = ''.join(c for c in text if not unicodedata.combining(c))
        # Convert to lowercase
        return text.lower()

    def normalize_author_name(self, author):
        """Create variations of author name for searching"""
        if not author:
            return []
        
        # Normalize the original name
        normalized = self.normalize_text(author)
        variations = {normalized}  # Using set to avoid duplicates
        
        # Split the name into parts
        parts = normalized.split()
        if len(parts) >= 2:
            # Add "lastname firstname" variation
            variations.add(f"{parts[-1]} {' '.join(parts[:-1])}")
            # Add "firstname lastname" variation
            variations.add(f"{' '.join(parts[1:])} {parts[0]}")
            
        return list(variations)

    def create_search_widgets(self):
        # Search label with modern font
        search_label = tk.Label(self.left_frame, text="ISBN Keresés",
                              font=('Segoe UI', 12, 'bold'),
                              bg=self.colors['frame_bg'], fg=self.colors['text'])
        search_label.pack(pady=(20, 10))

        # Modern search entry
        search_frame = tk.Frame(self.left_frame, bg=self.colors['frame_bg'])
        search_frame.pack(fill='x', padx=15)
        
        self.search_var = tk.StringVar()
        self.search_entry = tk.Entry(search_frame, textvariable=self.search_var,
                                   font=('Segoe UI', 9),
                                   relief=tk.FLAT,
                                   bg=self.colors['entry_bg'],
                                   fg=self.colors['entry_fg'],
                                   insertbackground=self.colors['text'])
        self.search_entry.pack(fill='x', ipady=5)
        self.search_entry.bind('<Return>', lambda event: self.search_book())

        # Modern buttons
        button_frame = tk.Frame(self.left_frame, bg=self.colors['frame_bg'])
        button_frame.pack(pady=10)

        search_button = ModernButton(button_frame, text="Keresés",
                                   command=self.search_book)
        search_button.pack(side=tk.LEFT, padx=2)

        upload_button = ModernButton(button_frame, text="Feltöltés",
                                   command=self.upload_to_excel)
        upload_button.pack(side=tk.LEFT, padx=2)

        ocr_button = ModernButton(button_frame, text="Borító OCR",
                                 command=self.perform_cover_ocr)
        ocr_button.pack(side=tk.LEFT, padx=2)

        # Cover frame with border
        self.cover_frame = tk.Frame(self.left_frame, bg=self.colors['frame_bg'],
                                  highlightbackground=self.colors['border'],
                                  highlightthickness=1)
        self.cover_frame.pack(pady=10, padx=10)

        self.cover_label = tk.Label(self.cover_frame, bg=self.colors['frame_bg'])
        self.cover_label.pack(padx=5, pady=5)

        # Book info frame with border
        self.result_frame = tk.Frame(self.left_frame, bg=self.colors['frame_bg'],
                                   highlightbackground=self.colors['border'],
                                   highlightthickness=1)
        self.result_frame.pack(fill='x', padx=10, pady=(0, 10))
        self.result_frame.pack_propagate(False)
        self.result_frame.configure(height=150)  # Fix magasság beállítása

        # Modern labels for book information with consistent styling
        self.title_label = tk.Label(self.result_frame, text="",
                                  font=('Segoe UI', 10, 'bold'),
                                  bg=self.colors['frame_bg'], fg=self.colors['text'],
                                  wraplength=180)
        self.title_label.pack(pady=(10, 5))

        self.author_label = tk.Label(self.result_frame, text="",
                                   font=('Segoe UI', 10),
                                   bg=self.colors['frame_bg'], fg=self.colors['text'],
                                   wraplength=180)
        self.author_label.pack(pady=5)

        self.year_label = tk.Label(self.result_frame, text="",
                                 font=('Segoe UI', 10),
                                 bg=self.colors['frame_bg'], fg=self.colors['text'],
                                 wraplength=180)
        self.year_label.pack(pady=(5, 10))

    def create_right_search_widgets(self):
        # Search frame with modern styling
        search_frame = tk.Frame(self.right_frame, bg=self.colors['frame_bg'])
        search_frame.pack(fill='x', padx=5, pady=5)

        # General search container
        general_container = tk.Frame(search_frame, bg=self.colors['frame_bg'])
        general_container.pack(fill='x')

        general_label = tk.Label(general_container, text="Általános keresés:",
                                font=('Segoe UI', 10, 'bold'),
                                bg=self.colors['frame_bg'], fg=self.colors['text'])
        general_label.pack(anchor='w')

        general_controls = tk.Frame(general_container, bg=self.colors['frame_bg'])
        general_controls.pack(fill='x', pady=(5, 0))

        self.search_type_var = tk.StringVar(value="Cím")
        self.search_type_combo = ttk.Combobox(general_controls,
                                             textvariable=self.search_type_var,
                                             values=("Szerző", "Cím", "ISBN"),
                                             state="readonly",
                                             width=12)
        self.search_type_combo.pack(side='left', padx=(0, 5))
        self.search_type_combo.set("Cím")

        self.general_search_var = tk.StringVar()
        self.general_search_entry = tk.Entry(general_controls,
                                            textvariable=self.general_search_var,
                                            font=('Segoe UI', 9),
                                            relief=tk.FLAT,
                                            bg=self.colors['entry_bg'],
                                            fg=self.colors['entry_fg'],
                                            insertbackground=self.colors['text'])
        self.general_search_entry.pack(side='left', fill='x', expand=True, ipady=5)
        self.general_search_entry.bind('<Return>', lambda event: self.perform_general_search())

        general_search_button = ModernButton(general_controls, text="Keresés",
                                            command=self.perform_general_search)
        general_search_button.pack(side='left', padx=(5, 0))

        # Search fields container
        fields_container = tk.Frame(search_frame, bg=self.colors['frame_bg'])
        fields_container.pack(fill='x', pady=(10, 0))

        # Author search container
        author_container = tk.Frame(fields_container, bg=self.colors['frame_bg'])
        author_container.pack(side='left', padx=(0, 10))

        # Author search with modern styling
        author_label = tk.Label(author_container, text="Szerző keresés:",
                              font=('Segoe UI', 9, 'bold'),
                              bg=self.colors['frame_bg'], fg=self.colors['text'])
        author_label.pack(anchor='w')

        self.author_search_var = tk.StringVar()
        self.author_search_entry = tk.Entry(author_container,
                                          textvariable=self.author_search_var,
                                          width=20,
                                          font=('Segoe UI', 9),
                                          relief=tk.FLAT,
                                          bg=self.colors['entry_bg'])
        self.author_search_entry.pack(anchor='w', ipady=5)
        self.author_search_entry.bind('<Return>', lambda event: self.search_all())

        # Title search container
        title_container = tk.Frame(fields_container, bg=self.colors['frame_bg'])
        title_container.pack(side='left')

        # Title search with modern styling
        title_label = tk.Label(title_container, text="Könyvcím keresés:",
                             font=('Segoe UI', 9, 'bold'),
                             bg=self.colors['frame_bg'], fg=self.colors['text'])
        title_label.pack(anchor='w')

        self.title_search_var = tk.StringVar()
        self.title_search_entry = tk.Entry(title_container,
                                         textvariable=self.title_search_var,
                                         width=20,
                                         font=('Segoe UI', 9),
                                         relief=tk.FLAT,
                                         bg=self.colors['entry_bg'])
        self.title_search_entry.pack(anchor='w', ipady=5)
        self.title_search_entry.bind('<Return>', lambda event: self.search_all())

        # Controls container
        controls_container = tk.Frame(search_frame, bg=self.colors['frame_bg'])
        controls_container.pack(fill='x', pady=(5, 0))

        # Modern search button
        search_button = ModernButton(controls_container, text="Keresés",
                                   command=self.search_all)
        search_button.pack(side='left')

        # Modern checkbox
        self.search_mode_var = tk.BooleanVar(value=False)
        search_mode_cb = tk.Checkbutton(controls_container, text="Helyi keresés",
                                      variable=self.search_mode_var,
                                      bg=self.colors['frame_bg'], fg=self.colors['text'],
                                      activebackground=self.colors['frame_bg'],
                                      font=('Segoe UI', 9),
                                      command=self.on_search_mode_change)
        search_mode_cb.pack(side='left', padx=(10, 0))

        # Create modern table
        self.create_results_table()

    def create_results_table(self):
        # Table frame with modern styling
        table_frame = tk.Frame(self.right_frame, bg=self.colors['frame_bg'])
        table_frame.pack(fill='both', expand=True, padx=5, pady=(5, 5))

        # Create custom header frame
        header_frame = tk.Frame(table_frame, bg='#2196F3')
        header_frame.pack(fill='x', pady=(0, 0))

        # Calculate column widths
        total_width = 480 - 30  # Right frame width minus padding and scrollbar
        widths = {
            'author': int(total_width * 0.35),
            'title': int(total_width * 0.5),
            'year': int(total_width * 0.15)
        }

        # Create header labels
        headers = [
            ('author', 'SZERZŐ'),
            ('title', 'KÖNYV CÍME'),
            ('year', 'KIADÁS ÉVE')
        ]

        # Modern treeview with custom style
        self.tree = ttk.Treeview(table_frame, columns=('author', 'title', 'year'),
                                show='headings', height=15,
                                style="Custom.Treeview")

        # Configure columns
        for col, text in headers:
            self.tree.column(col, width=widths[col], minwidth=widths[col])
            self.tree.heading(col, text=text)

        # Configure tags
        self.tree.tag_configure('match', background=self.colors['match_bg'])
        self.tree.tag_configure('normal', background=self.colors['tree_bg'])

        # Modern scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient='vertical',
                                command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Pack elements
        self.tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')

        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_tree_selection)

        # Create context menu
        self.context_menu = tk.Menu(self.root, tearoff=0, bg='white', fg='black',
                                  activebackground='#2196F3', activeforeground='white')
        self.context_menu.add_command(label="Hiányzó adatok keresése",
                                    command=self.complete_missing_data)

        # Bind right click to show context menu
        self.tree.bind('<Button-3>', self.show_context_menu)
        
        # Enable alternating row colors
        def fixed_map(option):
            return [elm for elm in self.style.map('Custom.Treeview', query_opt=option)
                   if elm[:2] != ('!disabled', '!selected')]
        
        self.style.map('Custom.Treeview', **dict(background=fixed_map('background')))

    def show_context_menu(self, event):
        """Show context menu on right click"""
        try:
            # Select row under cursor
            item = self.tree.identify_row(event.y)
            if item:
                self.tree.selection_set(item)
                self.context_menu.tk_popup(event.x_root, event.y_root)
        finally:
            self.context_menu.grab_release()

    def on_tree_selection(self, event):
        """Update book details when a table row is selected."""
        selected_items = self.tree.selection()
        if not selected_items:
            return

        item = selected_items[0]
        values = self.tree.item(item)['values']
        if not values or len(values) < 3:
            return

        book_info = {
            'author': values[0],
            'title': values[1],
            'year': values[2]
        }
        self.display_book_info(book_info)

    def search_book(self, isbn=None, add_to_table=True, show_messages=True):
        isbn_value = (isbn or self.search_var.get()).strip()
        if not isbn_value:
            if show_messages:
                messagebox.showwarning("Figyelmeztetés", "Kérjük, adjon meg egy ISBN számot!")
            return None

        if not self.validate_isbn(isbn_value):
            if show_messages:
                messagebox.showerror("Hiba", "Kérjük, adjon meg érvényes ISBN számot")
            return None

        try:
            # Try Google Books API first
            google_book = self.search_google_books(isbn_value)
            # Try OpenLibrary API
            openlibrary_book = self.search_openlibrary(isbn_value)

            if google_book or openlibrary_book:
                # Prefer Google Books data, fall back to OpenLibrary
                book_data = google_book if google_book else openlibrary_book
                self.display_book_info(book_data)

                if add_to_table:
                    self.clear_results()
                    table_entry = {
                        'author': book_data['author'],
                        'title': book_data['title'],
                        'year': book_data['year']
                    }
                    item = self.add_book_to_table(table_entry)
                    if item:
                        self.tree.selection_set(item)
                        self.tree.focus(item)
                        self.tree.see(item)
                return book_data
            else:
                if show_messages:
                    messagebox.showinfo("Nem található", "Nem található könyv ezzel az ISBN számmal")
                self.clear_display()

        except Exception as e:
            if show_messages:
                messagebox.showerror("Hiba", f"Hiba történt: {str(e)}")
            self.clear_display()

        return None

    def search_google_books(self, isbn):
        url = f"https://www.googleapis.com/books/v1/volumes?q=isbn:{isbn}"
        response = requests.get(url)
        data = response.json()

        if 'items' in data and len(data['items']) > 0:
            book = data['items'][0]['volumeInfo']
            return {
                'source': 'google',
                'author': ', '.join(book.get('authors', ['Ismeretlen'])),
                'title': book.get('title', 'Ismeretlen'),
                'year': book.get('publishedDate', 'Ismeretlen')[:4],
                'cover_url': book.get('imageLinks', {}).get('thumbnail', None)
            }
        return None

    def search_openlibrary(self, isbn):
        url = f"https://openlibrary.org/api/books?bibkeys=ISBN:{isbn}&format=json&jscmd=data"
        response = requests.get(url)
        data = response.json()
        
        book_key = f"ISBN:{isbn}"
        if book_key in data:
            book = data[book_key]
            return {
                'source': 'openlibrary',
                'author': ', '.join([author.get('name', 'Ismeretlen') for author in book.get('authors', [])]),
                'title': book.get('title', 'Ismeretlen'),
                'year': book.get('publish_date', 'Ismeretlen')[:4],
                'cover_url': book.get('cover', {}).get('medium', None)
            }
        return None

    def search_all(self, author=None, title=None):
        self.clear_results()
        
        if author is None and title is None:
            author_value = self.author_search_var.get().strip()
            title_value = self.title_search_var.get().strip()
        else:
            author_value = author.strip() if author else ""
            title_value = title.strip() if title else ""
            self.author_search_var.set(author_value)
            self.title_search_var.set(title_value)

        if not author_value and not title_value:
            messagebox.showwarning("Figyelmeztetés", "Kérjük, adjon meg legalább egy keresési feltételt!")
            return []

        if self.search_mode_var.get():
            results = self.search_local(author_value, title_value)
        else:
            results = self.search_online(author_value, title_value)

        return results

    def perform_general_search(self):
        query = self.general_search_var.get().strip()
        if not query:
            messagebox.showwarning("Figyelmeztetés", "Kérjük, adjon meg keresési kifejezést!")
            return

        search_type = self.search_type_var.get()
        if search_type == "ISBN":
            self.search_var.set(query)
            self.search_book(isbn=query, add_to_table=True, show_messages=True)
            return

        if search_type == "Szerző":
            results = self.search_all(author=query, title="")
        else:
            results = self.search_all(author="", title=query)

        if results:
            self.select_first_result()

    def on_search_mode_change(self):
        self.clear_results()

    def clear_results(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

    def select_first_result(self):
        items = self.tree.get_children()
        if not items:
            return
        first_item = items[0]
        self.tree.selection_set(first_item)
        self.tree.focus(first_item)
        self.tree.see(first_item)
        self.on_tree_selection(None)

    def search_local(self, author, title):
        if not os.path.exists(self.excel_file):
            messagebox.showwarning("Figyelmeztetés", "A helyi adatbázis még üres!")
            return []

        try:
            wb = load_workbook(self.excel_file)
            ws = wb.active

            # Get headers
            headers = [cell.value for cell in ws[1]]
            if headers != ["Szerző", "Cím", "Kiadás éve"]:
                messagebox.showerror("Hiba", "Az Excel fájl formátuma nem megfelelő!")
                return []

            # Normalize search terms
            author_variations = self.normalize_author_name(author)
            normalized_title = self.normalize_text(title)

            # Search in rows
            found = False
            results = []
            for row in ws.iter_rows(min_row=2):  # Skip header row
                row_author = self.normalize_text(str(row[0].value or ""))
                row_title = self.normalize_text(str(row[1].value or ""))
                
                # Check if row matches search criteria
                author_match = not author or any(variation in row_author or row_author in variation 
                                               for variation in author_variations)
                title_match = not title or normalized_title in row_title

                if author_match and title_match:
                    book = {
                        'author': row[0].value or 'Ismeretlen',
                        'title': row[1].value or 'Ismeretlen',
                        'year': row[2].value or 'Ismeretlen'
                    }
                    self.add_book_to_table(book)
                    found = True
                    results.append(book)

            if not found:
                messagebox.showinfo("Információ", "Nincs találat a helyi adatbázisban.")

            return results

        except Exception as e:
            messagebox.showerror("Hiba", f"Hiba történt a helyi keresés során: {str(e)}")
            return []

    def search_online(self, author, title):
        try:
            # First, load database entries for comparison
            database_entries = self.load_database_entries()
            results = []

            # Get author name variations
            author_variations = self.normalize_author_name(author)
            
            # Search in Google Books
            if author or title:
                query_parts = []
                if author:
                    query_parts.append(f"inauthor:{author}")
                if title:
                    query_parts.append(f"intitle:{title}")
                
                query = "+".join(query_parts)
                url = f"https://www.googleapis.com/books/v1/volumes?q={query}&maxResults=20&langRestrict=hu"
                response = requests.get(url)
                data = response.json()

                if 'items' in data:
                    for item in data['items']:
                        book = item['volumeInfo']
                        self.add_book_to_table(book, database_entries)
                        author_value, title_value, year_value = self.resolve_book_fields(book)
                        results.append({
                            'author': author_value,
                            'title': title_value,
                            'year': year_value
                        })

            # Search in OpenLibrary
            if author or title:
                ol_query = []
                if author:
                    ol_query.append(f"author={author}")
                if title:
                    ol_query.append(f"title={title}")
                
                ol_url = f"https://openlibrary.org/search.json?{'&'.join(ol_query)}&limit=20"
                ol_response = requests.get(ol_url)
                ol_data = ol_response.json()

                if 'docs' in ol_data:
                    for doc in ol_data['docs']:
                        authors_list = doc.get('author_name')
                        if isinstance(authors_list, list):
                            authors = authors_list
                        elif authors_list:
                            authors = [authors_list]
                        else:
                            authors = ['Ismeretlen']
                        book = {
                            'authors': authors,
                            'title': doc.get('title', 'Ismeretlen'),
                            'year': doc.get('first_publish_year', 'Ismeretlen')
                        }
                        self.add_book_to_table(book, database_entries)
                        author_value, title_value, year_value = self.resolve_book_fields(book)
                        results.append({
                            'author': author_value,
                            'title': title_value,
                            'year': year_value
                        })

            if not results:
                messagebox.showinfo("Információ", "Nincs találat az online keresésben.")

            return results

        except Exception as e:
            messagebox.showerror("Hiba", f"Hiba történt az online keresésnél: {str(e)}")
            return []

    def load_database_entries(self):
        """Load entries from the Excel database"""
        database_entries = []
        if os.path.exists(self.excel_file):
            try:
                wb = load_workbook(self.excel_file)
                ws = wb.active
                
                # Skip header row
                for row in ws.iter_rows(min_row=2):
                    if row[0].value and row[1].value:  # Only add if author and title exist
                        database_entries.append({
                            'author': str(row[0].value),
                            'title': str(row[1].value),
                            'year': str(row[2].value) if row[2].value else 'Ismeretlen'
                        })
            except Exception:
                pass  # Silently fail if database can't be read
        return database_entries

    def is_book_in_database(self, book, database_entries):
        """Check if a book exists in the database entries"""
        if not database_entries:
            return False

        book_author = book.get('author')
        if not book_author:
            book_author = ', '.join(book.get('authors', ['Ismeretlen']))
        book_title = book.get('title', 'Ismeretlen')
        
        normalized_author = self.normalize_text(book_author)
        normalized_title = self.normalize_text(book_title)
        author_variations = self.normalize_author_name(book_author)

        for entry in database_entries:
            db_author = self.normalize_text(entry['author'])
            db_title = self.normalize_text(entry['title'])
            
            # Check for author match using variations
            author_match = any(variation in db_author or db_author in variation 
                             for variation in author_variations)
            
            # Check for title match
            title_match = normalized_title in db_title or db_title in normalized_title

            if author_match and title_match:
                return True
                
        return False

    def extract_year_value(self, value):
        """Extract a four-digit year from the given value."""
        if not value or value == 'Ismeretlen':
            return 'Ismeretlen'

        match = re.search(r'\d{4}', str(value))
        if match:
            return match.group(0)
        return 'Ismeretlen'

    def resolve_book_fields(self, book):
        """Resolve author, title, and year fields from different data sources."""
        if not book:
            return 'Ismeretlen', 'Ismeretlen', 'Ismeretlen'

        author = book.get('author')
        if not author:
            authors_list = book.get('authors')
            if isinstance(authors_list, list):
                author = ', '.join(authors_list) if authors_list else 'Ismeretlen'
            elif authors_list:
                author = str(authors_list)
        author = author or 'Ismeretlen'

        title = book.get('title') or 'Ismeretlen'

        year_value = (book.get('year') or
                      book.get('publishedDate') or
                      book.get('publish_date') or
                      book.get('first_publish_year'))
        year = self.extract_year_value(year_value)

        return author, title, year

    def add_book_to_table(self, book, database_entries=None):
        author, title, year = self.resolve_book_fields(book)
        
        # Check if this exact combination already exists in the table
        normalized_author = self.normalize_text(author)
        normalized_title = self.normalize_text(title)
        
        # Check for duplicates in the table
        existing_item = None
        for item in self.tree.get_children():
            values = self.tree.item(item)['values']
            if not values or len(values) < 3:
                continue
            if (self.normalize_text(values[0]) == normalized_author and 
                self.normalize_text(values[1]) == normalized_title and 
                str(values[2]) == year):
                existing_item = item
                break

        if existing_item:
            return existing_item

        # Determine if the book exists in database (for online search)
        in_database = False
        if database_entries is not None:
            in_database = self.is_book_in_database(book, database_entries)
            
        # Insert with appropriate tag
        item_id = self.tree.insert('', 'end', values=(author, title, year), 
                                  tags=('match' if in_database else 'normal',))

        # If there's a current book from ISBN search, check for matches
        if self.current_book_data:
            self.check_for_matches(self.current_book_data)

        return item_id

    def check_for_matches(self, book_data):
        """Check if the book matches any entry in the table and highlight matches"""
        if not book_data:
            return

        normalized_author = self.normalize_text(book_data['author'])
        normalized_title = self.normalize_text(book_data['title'])
        
        # Reset all rows to normal style
        for item in self.tree.get_children():
            self.tree.item(item, tags=('normal',))

        # Check each row for matches
        for item in self.tree.get_children():
            values = self.tree.item(item)['values']
            if values:
                table_author = self.normalize_text(str(values[0]))
                table_title = self.normalize_text(str(values[1]))
                
                # Check for matches using author name variations
                author_variations = self.normalize_author_name(book_data['author'])
                author_match = any(variation in table_author or table_author in variation 
                                 for variation in author_variations)
                
                # If both author and title match, highlight the row
                if author_match and normalized_title in table_title:
                    self.tree.item(item, tags=('match',))

    def display_book_info(self, book):
        # Display title
        title_text = book['title']
        self.title_label.config(text=title_text)

        # Display author
        author_text = book['author']
        self.author_label.config(text=author_text)

        # Display year
        year_text = book['year']
        self.year_label.config(text=year_text)

        # Store current book data
        self.current_book_data = {
            'author': book['author'],
            'title': book['title'],
            'year': book['year']
        }

        # Check for matches in the table
        self.check_for_matches(self.current_book_data)

        # Display cover image
        if book.get('cover_url'):
            try:
                image_url = book['cover_url'].replace('http://', 'https://')
                response = requests.get(image_url)
                img_data = Image.open(BytesIO(response.content))
                img_data = img_data.resize((150, 200), Image.Resampling.LANCZOS)
                img = ImageTk.PhotoImage(img_data)
                self.cover_label.config(image=img)
                self.cover_label.image = img
                self.cover_frame.pack(pady=10, padx=10)  # Show cover frame
            except Exception:
                self.clear_cover()
        else:
            self.clear_cover()
            self.cover_frame.pack_forget()  # Hide cover frame if no image

    def upload_to_excel(self):
        if not self.current_book_data:
            messagebox.showwarning("Figyelmeztetés", "Először keressen egy könyvet!")
            return
        
        try:
            if os.path.exists(self.excel_file):
                wb = load_workbook(self.excel_file)
                ws = wb.active
            else:
                wb = Workbook()
                ws = wb.active
                ws.append(["Szerző", "Cím", "Kiadás éve"])

            author = self.current_book_data['author']
            title = self.current_book_data['title']
            year = self.current_book_data['year']

            # Check for duplicates with normalized comparison
            normalized_author = self.normalize_text(author)
            normalized_title = self.normalize_text(title)
            
            duplicate = False
            for row in ws.iter_rows(min_row=2):
                if (self.normalize_text(str(row[0].value)) == normalized_author and 
                    self.normalize_text(str(row[1].value)) == normalized_title and 
                    str(row[2].value) == year):
                    duplicate = True
                    break

            if duplicate:
                messagebox.showinfo("Információ", "Ez a könyv már szerepel az adatbázisban!")
                return

            ws.append([author, title, year])
            wb.save(self.excel_file)
            messagebox.showinfo("Siker", "A könyv adatai sikeresen mentve az Excel fájlba!")
            
        except Exception as e:
            messagebox.showerror("Hiba", f"Hiba történt az Excel fájl kezelésekor: {str(e)}")

    def clear_display(self):
        self.title_label.config(text="")
        self.author_label.config(text="")
        self.year_label.config(text="")

        self.clear_cover()
        self.current_book_data = None
        
        # Reset all row colors
        for item in self.tree.get_children():
            self.tree.item(item, tags=('normal',))

    def clear_cover(self):
        self.cover_label.config(image="")
        self.cover_label.image = None

    def perform_cover_ocr(self):
        file_path = filedialog.askopenfilename(
            title="Válasszon könyvborító képet",
            filetypes=[
                ("Képfájlok", "*.png *.jpg *.jpeg *.bmp *.tiff *.webp"),
                ("Minden fájl", "*.*")
            ]
        )

        if not file_path:
            return

        try:
            with Image.open(file_path) as img:
                image = img.convert('RGB')
        except Exception as e:
            messagebox.showerror("Hiba", f"Nem sikerült megnyitni a képfájlt: {str(e)}")
            return

        try:
            raw_text = self.extract_text_from_image(image)
        except pytesseract.TesseractNotFoundError:
            messagebox.showerror(
                "Hiba",
                "A Tesseract OCR komponens nem található. "
                "Telepítse a Tesseract alkalmazást (pl. sudo apt install tesseract-ocr), majd próbálja újra."
            )
            return
        except Exception as e:
            messagebox.showerror("Hiba", f"OCR hiba történt: {str(e)}")
            return

        lines = self.prepare_ocr_lines(raw_text)
        if not lines:
            messagebox.showinfo("Információ", "Nem sikerült szöveget felismerni a kiválasztott borítóról.")
            return

        isbn_candidate = self.extract_isbn_from_text(' '.join(lines))
        if isbn_candidate:
            self.search_type_combo.set("ISBN")
            self.search_type_var.set("ISBN")
            self.general_search_var.set(isbn_candidate)
            self.search_var.set(isbn_candidate)
        else:
            meaningful_lines = [line for line in lines if len(line) > 3]
            if not meaningful_lines:
                messagebox.showinfo("Információ", "Nem találtam használható szöveget a borítón a kereséshez.")
                return

            # Válasszuk a leghosszabb sort címként
            meaningful_lines.sort(key=len, reverse=True)
            guessed_title = meaningful_lines[0]
            self.search_type_combo.set("Cím")
            self.search_type_var.set("Cím")
            self.general_search_var.set(guessed_title)

        self.perform_general_search()

    def extract_text_from_image(self, image):
        grayscale = image.convert('L')
        filtered = grayscale.filter(ImageFilter.MedianFilter())
        enhancer = ImageEnhance.Contrast(filtered)
        enhanced = enhancer.enhance(2)
        text = pytesseract.image_to_string(enhanced, config="--psm 6")
        return text

    def prepare_ocr_lines(self, raw_text):
        if not raw_text:
            return []

        lines = []
        for line in raw_text.splitlines():
            cleaned = re.sub(r'\s+', ' ', line.strip())
            if cleaned:
                lines.append(cleaned)
        return lines

    def extract_isbn_from_text(self, text):
        if not text:
            return None

        isbn_patterns = re.findall(r'(?:ISBN(?:-1[03])?:?\s*)?([0-9Xx][0-9Xx\-\s]{9,})', text)
        for candidate in isbn_patterns:
            cleaned = re.sub(r'[^0-9Xx]', '', candidate)
            if len(cleaned) == 13 and cleaned.isdigit():
                return cleaned
            if len(cleaned) == 10 and re.match(r'\d{9}[\dXx]', cleaned):
                return cleaned.upper()

        digits_only = re.findall(r'97[89][0-9]{10}|\d{9}[\dXx]', re.sub(r'\s+', '', text))
        for candidate in digits_only:
            cleaned = candidate.upper()
            if len(cleaned) == 13 or len(cleaned) == 10:
                return cleaned

        return None

    def validate_isbn(self, isbn):
        isbn = re.sub(r'[-\s]', '', isbn)
        return bool(re.match(r'^(\d{10}|\d{13})$', isbn))

    def complete_missing_data(self, event=None):
        selected_items = self.tree.selection()
        if not selected_items:
            messagebox.showwarning("Figyelmeztetés", "Kérjük, válasszon ki egy könyvet a táblázatból!")
            return

        item = selected_items[0]
        values = self.tree.item(item)['values']
        
        if not values:
            return

        author, title, year = values

        # Check which data is missing
        missing_data = []
        if author == 'Ismeretlen':
            missing_data.append('szerző')
        if title == 'Ismeretlen':
            missing_data.append('cím')
        if year == 'Ismeretlen':
            missing_data.append('év')

        if not missing_data:
            messagebox.showinfo("Információ", "A kiválasztott könyv minden adata ismert!")
            return

        # Start searching in a separate thread
        def search_thread():
            results = []
            search_query = title if title != 'Ismeretlen' else author
            
            if search_query != 'Ismeretlen':
                results = self.search_all(search_query)

            if results:
                # Update the UI in the main thread
                self.root.after(0, self.update_book_data, item, results)
            else:
                self.root.after(0, lambda: messagebox.showinfo("Információ", 
                    "Nem sikerült további adatokat találni a könyvhöz."))

        threading.Thread(target=search_thread, daemon=True).start()

    def update_book_data(self, item, results):
        if not results:
            return

        # Get current values
        current_values = self.tree.item(item)['values']
        author, title, year = current_values

        # Create a selection window
        select_window = tk.Toplevel(self.root)
        select_window.title("Válasszon a találatok közül")
        select_window.geometry("600x400")
        select_window.transient(self.root)
        select_window.grab_set()

        # Create a treeview for results
        result_tree = ttk.Treeview(select_window, columns=('author', 'title', 'year'),
                                 show='headings', height=10)
        
        result_tree.heading('author', text='Szerző')
        result_tree.heading('title', text='Könyv címe')
        result_tree.heading('year', text='Kiadás éve')

        for result in results:
            result_tree.insert('', 'end', values=(
                result['author'],
                result['title'],
                result['year']
            ))

        result_tree.pack(fill='both', expand=True, padx=5, pady=5)

        def apply_selection():
            selected = result_tree.selection()
            if selected:
                new_values = result_tree.item(selected[0])['values']
                # Update only missing or unknown values
                updated_values = [
                    new_values[0] if current_values[0] == 'Ismeretlen' else current_values[0],
                    new_values[1] if current_values[1] == 'Ismeretlen' else current_values[1],
                    new_values[2] if current_values[2] == 'Ismeretlen' else current_values[2]
                ]
                self.tree.item(item, values=updated_values)
            select_window.destroy()

        # Add buttons
        button_frame = tk.Frame(select_window)
        button_frame.pack(pady=5)
        
        tk.Button(button_frame, text="Alkalmaz", command=apply_selection).pack(side='left', padx=5)
        tk.Button(button_frame, text="Mégse", command=select_window.destroy).pack(side='left', padx=5)

if __name__ == "__main__":
    root = tk.Tk()
    app = Library(root)
    root.mainloop() 