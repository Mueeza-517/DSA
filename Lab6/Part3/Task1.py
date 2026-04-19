# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 16:20:16 2025

@author: User
"""

import tkinter as tk
from tkinter import ttk, messagebox

class ExcelGridView:
    def __init__(self, rows=10, cols=10):
        self.rows = rows
        self.cols = cols
        self.cells = {}
        self.current_row = 0
        self.current_col = 0
        
        self.setup_ui()
    
    def setup_ui(self):
        # Create main window
        self.root = tk.Tk()
        self.root.title("Simple Excel Grid")
        self.root.geometry("800x600")
        
        # Create address label
        self.address_label = ttk.Label(self.root, text="Selected: A1", font=('Arial', 12, 'bold'))
        self.address_label.grid(row=0, column=0, columnspan=self.cols+1, sticky='w', padx=10, pady=5)
        
        # Create control buttons
        button_frame = ttk.Frame(self.root)
        button_frame.grid(row=1, column=0, columnspan=self.cols+1, pady=10)
        
        ttk.Button(button_frame, text="Clear All", command=self.clear_all).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Save", command=self.save_data).pack(side='left', padx=5)
        
        # Create grid frame
        grid_frame = ttk.Frame(self.root)
        grid_frame.grid(row=2, column=0, columnspan=self.cols+1, padx=10, pady=10)
        
        # Create column headers (A, B, C, ...)
        for col in range(self.cols):
            header_label = ttk.Label(grid_frame, text=chr(65 + col), width=10, 
                                   relief='solid', background='lightgray')
            header_label.grid(row=0, column=col+1, sticky='nsew')
        
        # Create row headers (1, 2, 3, ...) and cells
        for row in range(self.rows):
            # Row header
            row_label = ttk.Label(grid_frame, text=str(row+1), width=5, 
                                relief='solid', background='lightgray')
            row_label.grid(row=row+1, column=0, sticky='nsew')
            
            # Data cells
            for col in range(self.cols):
                cell_var = tk.StringVar()
                cell_entry = ttk.Entry(grid_frame, textvariable=cell_var, width=10,
                                     justify='center', font=('Arial', 10))
                cell_entry.grid(row=row+1, column=col+1, sticky='nsew', padx=1, pady=1)
                
                # Store cell reference
                cell_id = f"{row}_{col}"
                self.cells[cell_id] = {
                    'entry': cell_entry,
                    'var': cell_var,
                    'row': row,
                    'col': col
                }
                
                # Bind events
                cell_entry.bind('<FocusIn>', lambda e, r=row, c=col: self.on_cell_select(r, c))
                cell_entry.bind('<Return>', lambda e, r=row, c=col: self.on_enter_pressed(r, c))
                cell_entry.bind('<KeyPress>', self.on_key_press)
        
        # Configure grid weights for responsiveness
        for i in range(self.cols + 1):
            grid_frame.columnconfigure(i, weight=1)
        for i in range(self.rows + 1):
            grid_frame.rowconfigure(i, weight=1)
        
        # Initialize first cell as selected
        self.highlight_cell(0, 0)
    
    def on_cell_select(self, row, col):
        """Handle cell selection"""
        self.current_row = row
        self.current_col = col
        self.update_address_label()
        self.highlight_cell(row, col)
    
    def on_enter_pressed(self, row, col):
        """Handle Enter key - move to next row"""
        next_row = (row + 1) % self.rows
        self.highlight_cell(next_row, col)
        return "break"  # Prevent default behavior
    
    def on_key_press(self, event):
        """Handle arrow key navigation"""
        if event.keysym in ['Up', 'Down', 'Left', 'Right']:
            new_row, new_col = self.current_row, self.current_col
            
            if event.keysym == 'Up' and self.current_row > 0:
                new_row -= 1
            elif event.keysym == 'Down' and self.current_row < self.rows - 1:
                new_row += 1
            elif event.keysym == 'Left' and self.current_col > 0:
                new_col -= 1
            elif event.keysym == 'Right' and self.current_col < self.cols - 1:
                new_col += 1
            
            if new_row != self.current_row or new_col != self.current_col:
                self.highlight_cell(new_row, new_col)
            
            return "break"  # Prevent default behavior
    
    def highlight_cell(self, row, col):
        """Highlight the currently selected cell"""
        # Reset all cell backgrounds
        for cell_id, cell_data in self.cells.items():
            cell_data['entry'].configure(style='TEntry')
        
        # Highlight current cell
        current_cell_id = f"{row}_{col}"
        if current_cell_id in self.cells:
            style = ttk.Style()
            style.configure('Highlighted.TEntry', fieldbackground='lightblue')
            self.cells[current_cell_id]['entry'].configure(style='Highlighted.TEntry')
            self.cells[current_cell_id]['entry'].focus_set()
        
        self.current_row = row
        self.current_col = col
        self.update_address_label()
    
    def update_address_label(self):
        """Update the address label with current cell position"""
        col_letter = chr(65 + self.current_col)
        address = f"{col_letter}{self.current_row + 1}"
        self.address_label.config(text=f"Selected: {address}")
    
    def clear_all(self):
        """Clear all cell values"""
        if messagebox.askyesno("Confirm", "Clear all cells?"):
            for cell_data in self.cells.values():
                cell_data['var'].set("")
    
    def save_data(self):
        """Save grid data (simulated - in real app, save to file)"""
        data = []
        for row in range(self.rows):
            row_data = []
            for col in range(self.cols):
                cell_id = f"{row}_{col}"
                value = self.cells[cell_id]['var'].get()
                row_data.append(value)
            data.append(row_data)
        
        # In a real application, you would save to CSV or Excel file
        print("Data saved (simulated):")
        for i, row in enumerate(data):
            print(f"Row {i+1}: {row}")
        
        messagebox.showinfo("Save", "Data saved successfully! (Check console for output)")
    
    def get_cell_value(self, row, col):
        """Get value from specific cell"""
        cell_id = f"{row}_{col}"
        return self.cells[cell_id]['var'].get()
    
    def set_cell_value(self, row, col, value):
        """Set value for specific cell"""
        cell_id = f"{row}_{col}"
        self.cells[cell_id]['var'].set(value)
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

# Alternative simple console version (if tkinter is not available)
class ConsoleExcelGrid:
    def __init__(self, rows=5, cols=5):
        self.rows = rows
        self.cols = cols
        self.grid = [['' for _ in range(cols)] for _ in range(rows)]
        self.current_row = 0
        self.current_col = 0
    
    def display_grid(self):
        """Display the grid in console"""
        print("\n" + "="*50)
        print("Excel Grid View (Console Version)")
        print("="*50)
        
        # Print column headers
        header = "     " + " ".join(f"{chr(65+i):>8}" for i in range(self.cols))
        print(header)
        print("    " + "+--------" * self.cols + "+")
        
        # Print rows with data
        for i in range(self.rows):
            row_display = f"{i+1:>3} |"
            for j in range(self.cols):
                cell_content = self.grid[i][j] if self.grid[i][j] else ''
                if i == self.current_row and j == self.current_col:
                    row_display += f"[{cell_content:>6}]|"
                else:
                    row_display += f" {cell_content:>6} |"
            print(row_display)
            print("    " + "+--------" * self.cols + "+")
        
        print(f"\nCurrent Cell: {chr(65 + self.current_col)}{self.current_row + 1}")
        print("Commands: W(Up), S(Down), A(Left), D(Right), E(Edit), C(Clear), Q(Quit)")
    
    def run_console(self):
        """Run the console version"""
        while True:
            self.display_grid()
            command = input("\nEnter command: ").upper().strip()
            
            if command == 'Q':
                break
            elif command == 'W' and self.current_row > 0:
                self.current_row -= 1
            elif command == 'S' and self.current_row < self.rows - 1:
                self.current_row += 1
            elif command == 'A' and self.current_col > 0:
                self.current_col -= 1
            elif command == 'D' and self.current_col < self.cols - 1:
                self.current_col += 1
            elif command == 'E':
                new_value = input(f"Enter value for {chr(65 + self.current_col)}{self.current_row + 1}: ")
                self.grid[self.current_row][self.current_col] = new_value
            elif command == 'C':
                self.grid = [['' for _ in range(self.cols)] for _ in range(self.rows)]
                print("Grid cleared!")
            else:
                print("Invalid command!")

# Main execution
if __name__ == "__main__":

    choice = input("Choose version (1 for GUI, 2 for Console): ").strip()
    
    if choice == "1":
        try:
            app = ExcelGridView(rows=8, cols=6)
            app.run()
        except ImportError:
            print("Tkinter not available. Using console version instead.")
            console_app = ConsoleExcelGrid(rows=6, cols=4)
            console_app.run_console()
    else:
        console_app = ConsoleExcelGrid(rows=6, cols=4)
        console_app.run_console()