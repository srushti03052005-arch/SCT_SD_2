import tkinter as tk
from tkinter import messagebox
import random

# Generate a random number
target_number = random.randint(1, 100)

# Function to check guess
def check_guess():
    try:
        user_guess = int(entry.get())
        if user_guess < target_number:
            messagebox.showinfo("Result", "Too low! Try again.")
        elif user_guess > target_number:
            messagebox.showinfo("Result", "Too high! Try again.")
        else:
            messagebox.showinfo("Result", "🎉 Correct! You guessed the number!")
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")

# Create GUI window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("300x200")
root.resizable(False, False)

# Title label
label = tk.Label(root, text="Guess a number between 1 and 100", font=("Arial", 12))
label.pack(pady=10)

# Input box
entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)

# Guess button
button = tk.Button(root, text="Check Guess", command=check_guess, font=("Arial", 12))
button.pack(pady=10)

# Start GUI loop
root.mainloop()