import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
import random
import winsound  # For sound effects (Windows only)

# ------------------- Global Game Variables -------------------
secret = 0
attempts = 0
min_range = 1
max_range = 100
guessed_set = set()
LEADERBOARD = []  # in-memory leaderboard

# ------------------- GUI Setup -------------------
root = tk.Tk()
root.title("🎯 Number Guessing Game Dashboard 🎯")
root.geometry("650x550")
root.resizable(False, False)
root.config(bg="#1e1e2f")  # Dark background

# ------------------- Styles -------------------
TITLE_FONT = ("Arial", 24, "bold")
LABEL_FONT = ("Arial", 14)
ENTRY_FONT = ("Arial", 14)
BUTTON_FONT = ("Arial", 12, "bold")
TEXT_COLOR = "#ffffff"
BUTTON_COLOR = "#4caf50"
BUTTON_HOVER_COLOR = "#45a049"
FEEDBACK_COLOR = "#f0a500"

# ------------------- Layout: Dashboard -------------------
# Header
title_label = tk.Label(root, text="Number Guessing Game Dashboard", font=TITLE_FONT, fg=TEXT_COLOR, bg="#1e1e2f")
title_label.pack(pady=15)

# Feedback panel
feedback_frame = tk.Frame(root, bg="#2e2e44", bd=2, relief="groove")
feedback_frame.pack(pady=10, fill="x", padx=20)
feedback_label = tk.Label(feedback_frame, text="Click 'New Game' to start", font=LABEL_FONT, fg=FEEDBACK_COLOR, bg="#2e2e44")
feedback_label.pack(pady=10)

# Stats panel
stats_frame = tk.Frame(root, bg="#2e2e44", bd=2, relief="groove")
stats_frame.pack(pady=10, fill="x", padx=20)
attempts_label = tk.Label(stats_frame, text="Attempts: 0", font=LABEL_FONT, fg=TEXT_COLOR, bg="#2e2e44")
attempts_label.pack(pady=5)
range_label = tk.Label(stats_frame, text="Range: N/A", font=LABEL_FONT, fg=TEXT_COLOR, bg="#2e2e44")
range_label.pack(pady=5)
hint_label = tk.Label(stats_frame, text="Hint: N/A", font=LABEL_FONT, fg=TEXT_COLOR, bg="#2e2e44")
hint_label.pack(pady=5)

# Input panel
input_frame = tk.Frame(root, bg="#1e1e2f")
input_frame.pack(pady=10)
entry_guess = tk.Entry(input_frame, font=ENTRY_FONT, justify="center", width=10)
entry_guess.pack(side="left", padx=10)
entry_guess.config(state="disabled")
submit_button = tk.Button(input_frame, text="Submit Guess", font=BUTTON_FONT, bg=BUTTON_COLOR, fg=TEXT_COLOR, width=15)
submit_button.pack(side="left", padx=10)

# Buttons panel
button_frame = tk.Frame(root, bg="#1e1e2f")
button_frame.pack(pady=10)
new_game_button = tk.Button(button_frame, text="New Game", font=BUTTON_FONT, bg="#2196f3", fg=TEXT_COLOR, width=15)
new_game_button.grid(row=0, column=0, padx=10)
leaderboard_button = tk.Button(button_frame, text="Leaderboard", font=BUTTON_FONT, bg="#ff9800", fg=TEXT_COLOR, width=15)
leaderboard_button.grid(row=0, column=1, padx=10)
quit_button = tk.Button(button_frame, text="Quit Game", font=BUTTON_FONT, bg="#f44336", fg=TEXT_COLOR, width=15)
quit_button.grid(row=0, column=2, padx=10)

# Leaderboard panel
leaderboard_frame = tk.Frame(root, bg="#2e2e44", bd=2, relief="groove")
leaderboard_frame.pack(pady=10, fill="both", expand=True, padx=20)
leaderboard_label = tk.Label(leaderboard_frame, text="🏆 Leaderboard 🏆\n", font=LABEL_FONT, fg=TEXT_COLOR, bg="#2e2e44", justify="left")
leaderboard_label.pack(anchor="nw", padx=10, pady=5)
total_games_label = tk.Label(leaderboard_frame, text="Total Games Played: 0", font=LABEL_FONT, fg=TEXT_COLOR, bg="#2e2e44")
total_games_label.pack(anchor="nw", padx=10, pady=5)

# ------------------- Sound Functions -------------------
def play_wrong_sound():
    winsound.Beep(600, 150)  # frequency 600Hz, duration 150ms

def play_correct_sound():
    winsound.Beep(1000, 300)  # frequency 1000Hz, duration 300ms

# ------------------- Game Functions -------------------
def start_game():
    global secret, attempts, min_range, max_range, guessed_set
    choice = messagebox.askquestion("Difficulty", "Choose difficulty:\nYes=Easy(1-10)\nNo=Medium(1-50)\nCancel=Hard(1-100)")
    if choice == "yes":
        min_range, max_range = 1, 10
    elif choice == "no":
        min_range, max_range = 1, 50
    else:
        min_range, max_range = 1, 100

    secret = random.randint(min_range, max_range)
    attempts = 0
    guessed_set = set()
    feedback_label.config(text=f"🎯 Guess a number between {min_range} and {max_range}")
    attempts_label.config(text="Attempts: 0")
    range_label.config(text=f"Range: {min_range} - {max_range}")
    hint_label.config(text="Hint: N/A")
    entry_guess.config(state="normal")
    submit_button.config(state="normal")
    entry_guess.delete(0, tk.END)
    entry_guess.focus_set()

def provide_hint(guess):
    distance = abs(secret - guess)
    if attempts >= 3:
        if distance <= 3:
            return "🔥 Very close! (within 3)"
        elif distance <= 10:
            return "💡 Within 10."
    if attempts >= 7:
        return f"⚡ Number is {'even' if secret % 2 == 0 else 'odd'}."
    return "Keep trying! 🎯"

def submit_guess(event=None):
    global attempts
    guess_str = entry_guess.get()
    try:
        guess = int(guess_str)
    except ValueError:
        messagebox.showwarning("Invalid Input", "Please enter a whole number.")
        return

    if guess < min_range or guess > max_range:
        messagebox.showwarning("Out of Range", f"Enter a number between {min_range} and {max_range}.")
        return

    if guess in guessed_set:
        feedback_label.config(text="❌ You already tried that number! 🎯")
        entry_guess.delete(0, tk.END)
        return

    guessed_set.add(guess)
    attempts += 1
    attempts_label.config(text=f"Attempts: {attempts}")

    if guess < secret:
        feedback_label.config(text=f"❌ Too low! 🎯")
        play_wrong_sound()
    elif guess > secret:
        feedback_label.config(text=f"❌ Too high! 🎯")
        play_wrong_sound()
    else:
        feedback_label.config(text=f"✅ Correct! Number was {secret} 🎯")
        play_correct_sound()
        messagebox.showinfo("Congratulations!", f"✅ You guessed it in {attempts} attempts! 🎉")
        entry_guess.config(state="disabled")
        submit_button.config(state="disabled")
        name = simpledialog.askstring("Name", "Enter your name for leaderboard:")
        if name:
            LEADERBOARD.append((name, attempts))
            update_leaderboard()
        return

    hint_label.config(text=f"Hint: {provide_hint(guess)}")
    entry_guess.delete(0, tk.END)

# ------------------- Leaderboard -------------------
def update_leaderboard():
    sorted_board = sorted(LEADERBOARD, key=lambda x: x[1])
    text = "🏆 Leaderboard 🏆\n"
    for i, (name, score) in enumerate(sorted_board[:10], start=1):
        if i == 1:
            text += f"🥇 {i}. {name} - {score} attempts\n"
        elif i == 2:
            text += f"🥈 {i}. {name} - {score} attempts\n"
        elif i == 3:
            text += f"🥉 {i}. {name} - {score} attempts\n"
        else:
            text += f"{i}. {name} - {score} attempts\n"
    leaderboard_label.config(text=text)
    total_games_label.config(text=f"Total Games Played: {len(LEADERBOARD)}")

def show_leaderboard():
    update_leaderboard()
    messagebox.showinfo("Leaderboard", leaderboard_label.cget("text"))

# ------------------- Quit Function -------------------
def quit_game():
    answer = messagebox.askyesno("Quit Game", "Are you sure you want to quit?")
    if answer:
        root.destroy()

# ------------------- Button & Keyboard Bindings -------------------
submit_button.config(command=submit_guess)
new_game_button.config(command=start_game)
leaderboard_button.config(command=show_leaderboard)
quit_button.config(command=quit_game)
root.bind('<Return>', submit_guess)

# Hover effect for buttons
def on_hover_enter(e):
    e.widget['bg'] = BUTTON_HOVER_COLOR
def on_hover_leave(e):
    if e.widget == new_game_button:
        e.widget['bg'] = "#2196f3"
    elif e.widget == leaderboard_button:
        e.widget['bg'] = "#ff9800"
    elif e.widget == quit_button:
        e.widget['bg'] = "#f44336"

new_game_button.bind("<Enter>", on_hover_enter)
new_game_button.bind("<Leave>", on_hover_leave)
leaderboard_button.bind("<Enter>", on_hover_enter)
leaderboard_button.bind("<Leave>", on_hover_leave)
quit_button.bind("<Enter>", on_hover_enter)
quit_button.bind("<Leave>", on_hover_leave)

# ------------------- Run GUI -------------------
root.mainloop()
