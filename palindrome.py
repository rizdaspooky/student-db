import tkinter as tk
from tkinter import messagebox

def check_palindrome():
    word = entry.get().strip()
    if not word:
        messagebox.showerror("Error", "Enter a word/phrase")
        return

    word_clean = word.lower().replace(" ", "")
    if word_clean == word_clean[::-1]:
        result.set(f"'{word}' is a palindrome")
    else:
        result.set(f"'{word}' is not a palindrome")

# GUI Setup
root = tk.Tk()
root.title("Word Palindrome Checker")

tk.Label(root, text="Enter word/phrase:").pack(pady=10)
entry = tk.Entry(root, width=30)
entry.pack(pady=5)

tk.Button(root, text="Check", command=check_palindrome).pack(pady=10)

result = tk.StringVar()
tk.Label(root, textvariable=result, font=("Arial", 10, "bold")).pack(pady=10)

root.mainloop()