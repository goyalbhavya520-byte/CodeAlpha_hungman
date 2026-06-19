import tkinter as tk
from tkinter import messagebox
import random

# List of words
words = ["python", "apple", "banana", "computer", "school"]

word = random.choice(words)
guessed_letters = []
attempts = 6

# Update display
def update_word():
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    word_label.config(text=display)

    if "_" not in display:
        messagebox.showinfo("Congratulations!", f"You guessed the word: {word}")
        root.destroy()

# Check guess
def guess_letter():
    global attempts

    letter = entry.get().lower()
    entry.delete(0, tk.END)

    if len(letter) != 1 or not letter.isalpha():
        messagebox.showwarning("Invalid", "Enter a single letter")
        return

    if letter in guessed_letters:
        messagebox.showinfo("Info", "Letter already guessed")
        return

    guessed_letters.append(letter)

    if letter not in word:
        attempts -= 1
        attempts_label.config(text=f"Attempts Left: {attempts}")

    update_word()

    if attempts == 0:
        messagebox.showerror("Game Over", f"The word was: {word}")
        root.destroy()

# GUI Window
root = tk.Tk()
root.title("Hangman Game")
root.geometry("400x300")
root.resizable(False, False)

title = tk.Label(root, text="🎮 Hangman Game", font=("Arial", 18, "bold"))
title.pack(pady=10)

word_label = tk.Label(root, text="", font=("Arial", 22))
word_label.pack(pady=20)

entry = tk.Entry(root, font=("Arial", 16), width=5, justify="center")
entry.pack()

guess_btn = tk.Button(root, text="Guess", font=("Arial", 14),
                      command=guess_letter)
guess_btn.pack(pady=10)

attempts_label = tk.Label(root, text=f"Attempts Left: {attempts}",
                          font=("Arial", 14))
attempts_label.pack()

update_word()

root.mainloop()