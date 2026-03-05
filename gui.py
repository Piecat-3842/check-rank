import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd
import threading

# We will reuse the function from main.py
from main import get_top_games

class App(tk.Tk):
    def __init__(self):
        super().__init__()

        self.title("Top Google Play Games Scraper")
        self.geometry("800x600")

        self.df = None

        # --- Frames ---
        input_frame = ttk.Frame(self, padding="10")
        input_frame.pack(fill=tk.X)

        tree_frame = ttk.Frame(self, padding="10")
        tree_frame.pack(fill=tk.BOTH, expand=True)

        button_frame = ttk.Frame(self, padding="10")
        button_frame.pack(fill=tk.X)

        # --- Input Widgets ---
        ttk.Label(input_frame, text="Country Code:").grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.country_entry = ttk.Entry(input_frame)
        self.country_entry.grid(row=0, column=1, padx=5, pady=5, sticky=tk.EW)
        self.country_entry.insert(0, "us")

        ttk.Label(input_frame, text="Language Code:").grid(row=0, column=2, padx=5, pady=5, sticky=tk.W)
        self.lang_entry = ttk.Entry(input_frame)
        self.lang_entry.grid(row=0, column=3, padx=5, pady=5, sticky=tk.EW)
        self.lang_entry.insert(0, "en")
        
        input_frame.columnconfigure(1, weight=1)
        input_frame.columnconfigure(3, weight=1)

        self.fetch_button = ttk.Button(input_frame, text="Get Top Games", command=self.start_fetching)
        self.fetch_button.grid(row=0, column=4, padx=10, pady=5)

        # --- Treeview for Data Display ---
        self.columns = ('Rank', 'Title', 'Developer', 'URL')
        self.tree = ttk.Treeview(tree_frame, columns=self.columns, show='headings')
        
        for col in self.columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150, anchor=tk.W)

        self.tree.heading('Title', text='Title')
        self.tree.column('Title', width=300)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        # --- Action Buttons ---
        self.save_button = ttk.Button(button_frame, text="Save to CSV", command=self.save_to_csv, state=tk.DISABLED)
        self.save_button.pack(side=tk.RIGHT, padx=5)

        # --- Status Bar ---
        self.status_var = tk.StringVar(value="Ready")
        self.status_bar = ttk.Label(self, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W, padding="2 5")
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
    def start_fetching(self):
        """Starts the data fetching process in a separate thread to avoid freezing the GUI."""
        self.fetch_button.config(state=tk.DISABLED)
        self.save_button.config(state=tk.DISABLED)
        self.status_var.set("Fetching data, please wait...")
        
        country = self.country_entry.get()
        lang = self.lang_entry.get()

        if not country or not lang:
            messagebox.showerror("Error", "Country and Language codes cannot be empty.")
            self.status_var.set("Ready")
            self.fetch_button.config(state=tk.NORMAL)
            return

        # Run the potentially long-running task in a separate thread
        thread = threading.Thread(target=self.fetch_data_thread, args=(country, lang))
        thread.start()

    def fetch_data_thread(self, country, lang):
        """The actual data fetching logic that runs in a thread."""
        self.df = get_top_games(country, lang)

        # Schedule the UI update to run on the main thread
        self.after(0, self.update_ui_after_fetch)

    def update_ui_after_fetch(self):
        """Updates the Treeview and GUI state after data has been fetched."""
        # Clear previous data
        for i in self.tree.get_children():
            self.tree.delete(i)
            
        if self.df is not None and not self.df.empty:
            for index, row in self.df.iterrows():
                self.tree.insert("", tk.END, values=list(row))
            self.status_var.set(f"Successfully fetched {len(self.df)} games.")
            self.save_button.config(state=tk.NORMAL)
        else:
            self.status_var.set("Failed to fetch data or no games found.")
            messagebox.showwarning("No Data", "Could not retrieve any game data. Please check your inputs or try again later.")
            
        self.fetch_button.config(state=tk.NORMAL)

    def save_to_csv(self):
        if self.df is not None and not self.df.empty:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                initialfile="top_games.csv"
            )
            if file_path:
                try:
                    self.df.to_csv(file_path, index=False, encoding='utf-8-sig')
                    self.status_var.set(f"Data saved to {file_path}")
                    messagebox.showinfo("Success", f"Successfully saved data to {file_path}")
                except IOError as e:
                    self.status_var.set("Error saving file.")
                    messagebox.showerror("Error", f"Could not save file: {e}")
        else:
            messagebox.showwarning("No Data", "There is no data to save.")


if __name__ == "__main__":
    app = App()
    app.mainloop()
