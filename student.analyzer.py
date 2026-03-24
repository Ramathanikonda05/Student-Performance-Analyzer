import tkinter as tk
from tkinter import messagebox, simpledialog
import numpy as np
import matplotlib.pyplot as plt

# ------------------ Student Class ------------------
class Student:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores  # Dictionary {subject: score}

    def average_score(self):
        return sum(self.scores.values()) / len(self.scores)

    def highest_score(self):
        return max(self.scores.values())

    def lowest_score(self):
        return min(self.scores.values())

# ------------------ Student Manager ------------------
class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student: Student):
        self.students.append(student)

    def get_all_averages(self):
        return np.array([s.average_score() for s in self.students])

    def get_subject_scores(self, subject):
        scores = [s.scores.get(subject, 0) for s in self.students]
        return np.array(scores)

# ------------------ Plotting Function ------------------
def plot_student_performance(manager: StudentManager):
    names = [s.name for s in manager.students]
    averages = manager.get_all_averages()

    plt.figure(figsize=(10, 5))
    plt.bar(names, averages, color='skyblue')
    plt.title("Student Average Scores")
    plt.xlabel("Students")
    plt.ylabel("Average Score")
    plt.ylim(0, 100)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()

# ------------------ Tkinter GUI ------------------
class StudentApp:
    def __init__(self, root):
        self.manager = StudentManager()
        self.root = root
        self.root.title("Student Performance Analyzer")
        self.build_gui()

    def build_gui(self):
        tk.Label(self.root, text="Student Performance Analyzer", font=("Arial", 16)).pack(pady=10)

        tk.Button(self.root, text="Add Student", command=self.add_student_dialog).pack(pady=5)
        tk.Button(self.root, text="Show Averages", command=self.show_averages).pack(pady=5)
        tk.Button(self.root, text="Plot Performance", command=self.plot_performance).pack(pady=5)
        tk.Button(self.root, text="Exit", command=self.root.quit).pack(pady=5)

    def add_student_dialog(self):
        name = simpledialog.askstring("Input", "Enter student name:")
        if not name:
            return

        scores = {}
        subjects = ['Math', 'Science', 'English']
        for subject in subjects:
            score = simpledialog.askinteger("Input", f"Enter {subject} score for {name} (0-100):", minvalue=0, maxvalue=100)
            if score is None:
                return
            scores[subject] = score

        student = Student(name, scores)
        self.manager.add_student(student)
        messagebox.showinfo("Success", f"Student '{name}' added successfully.")

    def show_averages(self):
        if not self.manager.students:
            messagebox.showwarning("Warning", "No students added yet.")
            return

        summary = ""
        for s in self.manager.students:
            summary += f"{s.name}: Avg={s.average_score():.2f}, High={s.highest_score()}, Low={s.lowest_score()}\n"

        messagebox.showinfo("Student Averages", summary)

    def plot_performance(self):
        if not self.manager.students:
            messagebox.showwarning("Warning", "No students added yet.")
            return
        plot_student_performance(self.manager)

# ------------------ Main App Start ------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()
