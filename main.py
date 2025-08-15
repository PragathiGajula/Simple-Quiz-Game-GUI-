import json
import tkinter as tk
from tkinter import messagebox, filedialog
import os

class QuizApp:
    def __init__(self, master, questions_file="questions.json"):
        self.master = master
        master.title("Simple Quiz Game")
        master.geometry("600x400")
        master.resizable(False, False)

        # Always load JSON from same folder as this script
        base_path = os.path.dirname(__file__)
        questions_file = os.path.join(base_path, questions_file)

        # Load questions
        with open(questions_file, 'r', encoding='utf-8') as f:
            self.questions = json.load(f)

        self.index = 0
        self.score = 0
        self.selected = tk.IntVar(value=-1)

        # Widgets
        self.q_label = tk.Label(master, text="", wraplength=550, font=("Arial", 14))
        self.q_label.pack(pady=(20,10))

        self.radio_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(master, text="", variable=self.selected, value=i,
                                wraplength=500, anchor='w', justify='left', font=("Arial", 12))
            rb.pack(fill='x', padx=20, pady=2)
            self.radio_buttons.append(rb)

        self.btn_frame = tk.Frame(master)
        self.btn_frame.pack(pady=15)

        self.next_btn = tk.Button(self.btn_frame, text="Next", command=self.next_question, width=12)
        self.next_btn.grid(row=0, column=0, padx=5)

        self.save_btn = tk.Button(self.btn_frame, text="Save Results", command=self.save_results, width=12)
        self.save_btn.grid(row=0, column=1, padx=5)

        self.restart_btn = tk.Button(self.btn_frame, text="Restart", command=self.restart, width=12)
        self.restart_btn.grid(row=0, column=2, padx=5)

        self.status_label = tk.Label(master, text="Question 0/0 | Score: 0", font=("Arial", 10))
        self.status_label.pack()

        self.load_question()

    def load_question(self):
        if self.index < len(self.questions):
            q = self.questions[self.index]
            self.q_label.config(text=f"Q{self.index+1}. {q['question']}")
            self.selected.set(-1)
            for i, opt in enumerate(q['options']):
                self.radio_buttons[i].config(text=opt)
            self.update_status()
        else:
            self.show_result()

    def next_question(self):
        if self.index >= len(self.questions):
            self.show_result()
            return
        sel = self.selected.get()
        if sel == -1:
            messagebox.showwarning("No selection", "Please select an option before proceeding.")
            return
        correct = self.questions[self.index]['answer']
        if sel == correct:
            self.score += 1
        self.index += 1
        if self.index < len(self.questions):
            self.load_question()
        else:
            self.show_result()

    def update_status(self):
        self.status_label.config(text=f"Question {min(self.index+1, len(self.questions))}/{len(self.questions)} | Score: {self.score}")

    def show_result(self):
        messagebox.showinfo("Quiz Completed", f"Your score: {self.score} / {len(self.questions)}")
        self.status_label.config(text=f"Completed | Score: {self.score} / {len(self.questions)}")

    def save_results(self):
        filename = filedialog.asksaveasfilename(defaultextension='.txt', filetypes=[('Text files','*.txt')], title='Save quiz results')
        if not filename:
            return
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"Score: {self.score} / {len(self.questions)}\n")
            f.write("Detailed answers:\n")
            for i, q in enumerate(self.questions):
                f.write(f"Q{i+1}. {q['question']}\n")
                f.write(f"  Correct answer: {q['options'][q['answer']]}\n")
        messagebox.showinfo('Saved', f'Results saved to {filename}')

    def restart(self):
        self.index = 0
        self.score = 0
        self.selected.set(-1)
        self.load_question()

if __name__ == '__main__':
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
