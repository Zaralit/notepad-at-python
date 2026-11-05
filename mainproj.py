
# Making of Notepad

# Import tkinter
import tkinter as tk
from tkinter import filedialog, messagebox

# Main window creation
root = tk.Tk()
root.title("Simple Text Editor")
root.geometry("800x600")
from pathlib import Path

icon_path = Path(__file__).resolve().parent / "icom.png"

icon = tk.PhotoImage(file=str(icon_path))
root.iconphoto(True, icon)
# Create text area
text = tk.Text(
    root,
    wrap=tk.WORD,
    font=("Helvetica", 18),
    background="yellow",
    foreground="red"
)

text.pack(expand=True, fill=tk.BOTH)

# Function creation

# Function 1: Create a new file
def create_file():
    text.delete(1.0, tk.END)


# Function 2: Open a file
def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "r") as file:
            text.delete(1.0, tk.END)
            text.insert(tk.END, file.read())


# Function 3: Save a file
def save():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w") as file:
            file.write(text.get(1.0, tk.END))

        messagebox.showinfo("Info", "File saved successfully")


# Create main menu bar
menu_bar = tk.Menu(root)
root.config(menu=menu_bar)

#create a dropdown menu
file_dropdown=tk.Menu(menu_bar,tearoff=0)

#file dropdown to menu bar
menu_bar.add_cascade(label="file",menu=file_dropdown)
#opn in menu
file_dropdown.add_command(label="new", command=create_file)
file_dropdown.add_command(label="open",command=open_file)
file_dropdown.add_command(label="save", command=save)
file_dropdown.add_command(label="exit",command=root.quit)
# Run application
root.mainloop()
