"""
Project Statement:
Develop a Python application to analyze student performance by recording scores, calculating averages,
and visualizing results using matplotlib. The project should have a GUI interface for user interaction.
"""

import tkinter as tk
from tkinter import messagebox
import numpy as np
import matplotlib.pyplot as plt

class Student:
    def __init__(self, name):
        self.name = name
        self.scores = []

    def add_score(self, score):
        self.scores.append(score)

    def average_score(self):
        return np.mean(self.scores) if self.scores else 0

class StudentManager:
    def __init__(self):
        self.students = {}

    def add_student(self, name):
        if name not in self.students:
            self.students[name] = Student(name)
            return True
        return False

    def add_score_to_student(self, name, score):
        if name in self.students:
            self.students[name].add_score(score)
            return True
        return False

    def get_average_scores(self):
        return {name: student.average_score() for name, student in self.students.items()}

def plot_performance(manager):
    names = list(manager.students.keys())
    averages = [student.average_score() for student in manager.students.values()]
    plt.bar(names, averages, color='skyblue')
    plt.title("Student Average Scores")
    plt.xlabel("Students")
    plt.ylabel("Average Score")
    plt.ylim(0, 100)
    plt.show()

class StudentApp:
    def __init__(self, root):
        self.manager = StudentManager()
        self.root = root
        self.root.title("Student Performance Analyzer")
        self.build_gui()

    def build_gui(self):
        tk.Label(self.root, text="Student Name:").grid(row=0, column=0)
        self.entry_name = tk.Entry(self.root)
        self.entry_name.grid(row=0, column=1)
        tk.Button(self.root, text="Add Student", command=self.add_student).grid(row=0, column=2)

        tk.Label(self.root, text="Score:").grid(row=1, column=0)
        self.entry_score = tk.Entry(self.root)
        self.entry_score.grid(row=1, column=1)

        tk.Label(self.root, text="Select Student:").grid(row=2, column=0)
        self.selected_student = tk.StringVar(self.root)
        self.dropdown = tk.OptionMenu(self.root, self.selected_student, ())
        self.dropdown.grid(row=2, column=1)

        tk.Button(self.root, text="Add Score", command=self.add_score).grid(row=1, column=2)
        tk.Button(self.root, text="Show Averages", command=self.show_averages).grid(row=3, column=0)
        tk.Button(self.root, text="Visualize", command=self.visualize).grid(row=3, column=1)

        self.text_output = tk.Text(self.root, height=10, width=40)
        self.text_output.grid(row=4, column=0, columnspan=3)

    def update_dropdown(self):
        menu = self.dropdown["menu"]
        menu.delete(0, "end")
        for name in self.manager.students.keys():
            menu.add_command(label=name, command=lambda value=name: self.selected_student.set(value))
        if self.manager.students:
            self.selected_student.set(next(iter(self.manager.students)))

    def add_student(self):
        name = self.entry_name.get().strip()
        if name and self.manager.add_student(name):
            messagebox.showinfo("Success", f"Added student {name}")
            self.entry_name.delete(0, 'end')
            self.update_dropdown()
        else:
            messagebox.showwarning("Warning", "Student already exists or invalid name")

    def add_score(self):
        student = self.selected_student.get()
        try:
            score = float(self.entry_score.get())
            if 0 <= score <= 100:
                if self.manager.add_score_to_student(student, score):
                    messagebox.showinfo("Success", f"Added score {score} to {student}")
                    self.entry_score.delete(0, 'end')
                else:
                    messagebox.showerror("Error", "Student not found")
            else:
                messagebox.showerror("Error", "Score must be between 0 and 100")
        except ValueError:
            messagebox.showerror("Error", "Invalid score")

    def show_averages(self):
        averages = self.manager.get_average_scores()
        self.text_output.delete('1.0', tk.END)
        for name, avg in averages.items():
            self.text_output.insert(tk.END, f"{name}: {avg:.2f}\n")

    def visualize(self):
        plot_performance(self.manager)

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()

print("Project submission complete.")
