import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    """Generate a random password based on user input."""
    try:
        # Get the input from entry field
        length_str = entry_length.get()
        
        if not length_str:
            messagebox.showwarning("Input Error", "Please enter a number of characters.")
            return
        
        length = int(length_str)
        
        # Validate length (must be greater than 6 and not exceed 100)
        if length <= 6:
            messagebox.showwarning("Invalid Length", "Password must be more than 6 characters. Please try again.")
            entry_length.delete(0, tk.END)
            entry_length.focus()
            return
        
        if length > 100:
            messagebox.showwarning("Invalid Length", "Password cannot exceed 100 characters. Please try again.")
            entry_length.delete(0, tk.END)
            entry_length.focus()
            return
        
        # Generate password
        characters = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))
        
        # Display password
        result_label.config(text=f"Generated Password:\n{password}", fg="green")
        
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number.")
        entry_length.delete(0, tk.END)

def clear_fields():
    """Clear all input and output fields."""
    entry_length.delete(0, tk.END)
    result_label.config(text="Your password will appear here", fg="gray")
    entry_length.focus()

# Create main window
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x300")
root.config(bg="#f0f0f0")

# Title
title_label = tk.Label(root, text="Random Password Generator", font=("Arial", 16, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)

# Input frame
input_frame = tk.Frame(root, bg="#f0f0f0")
input_frame.pack(pady=10)

# Label for input
label = tk.Label(input_frame, text="Number of characters:", font=("Arial", 11), bg="#f0f0f0")
label.pack(side=tk.LEFT, padx=5)

# Entry field
entry_length = tk.Entry(input_frame, font=("Arial", 11), width=10)
entry_length.pack(side=tk.LEFT, padx=5)
entry_length.focus()

# Button frame
button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=15)

# Generate button
generate_btn = tk.Button(button_frame, text="Generate Password", command=generate_password, 
                         font=("Arial", 10), bg="#4CAF50", fg="white", padx=10, pady=5)
generate_btn.pack(side=tk.LEFT, padx=5)

# Clear button
clear_btn = tk.Button(button_frame, text="Clear", command=clear_fields, 
                      font=("Arial", 10), bg="#f44336", fg="white", padx=10, pady=5)
clear_btn.pack(side=tk.LEFT, padx=5)

# Result label
result_label = tk.Label(root, text="Your password will appear here", font=("Arial", 11), 
                        fg="gray", bg="#f0f0f0", wraplength=350)
result_label.pack(pady=20)

# Instructions
instructions = tk.Label(root, text="Note: Password must be more than 6 and not exceed 100 characters", 
                        font=("Arial", 9, "italic"), fg="#666", bg="#f0f0f0")
instructions.pack(pady=5)

# Run the application
root.mainloop()
