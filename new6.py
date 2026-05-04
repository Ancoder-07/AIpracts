import tkinter as tk
from tkinter import ttk

# --------- MEDICAL SYSTEM --------- #
class MedicalExpertSystemUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Medical Expert System")

        self.knowledge_base = {
            "Common Cold":      ["cough", "runny_nose", "sneezing", "sore_throat", "mild_fever"],
            "Influenza (Flu)":  ["high_fever", "chills", "body_ache", "headache", "fatigue"],
            "COVID-19":         ["fever", "dry_cough", "loss_of_taste_or_smell", "difficulty_breathing", "tiredness"],
            "Food Poisoning":   ["nausea", "vomiting", "diarrhea", "abdominal_pain", "mild_fever"],
            "Dengue":           ["high_fever", "severe_headache", "pain_behind_eyes", "joint_pain", "skin_rash"]
        }

        self.symptoms = sorted(list({s for v in self.knowledge_base.values() for s in v}))
        self.vars = {}

        self.build_ui()

    def build_ui(self):
        tk.Label(self.root, text="Select Your Symptoms", font=("Arial", 14, "bold")).pack(pady=10)

        frame = tk.Frame(self.root)
        frame.pack()

        # checkboxes
        for i, symptom in enumerate(self.symptoms):
            var = tk.IntVar()
            self.vars[symptom] = var

            cb = tk.Checkbutton(frame,
                                text=symptom.replace("_", " ").title(),
                                variable=var)
            cb.grid(row=i//2, column=i%2, sticky="w")

        tk.Button(self.root, text="Diagnose", command=self.diagnose).pack(pady=10)

        self.result_box = tk.Text(self.root, height=15, width=60)
        self.result_box.pack()

    def diagnose(self):
        self.result_box.delete("1.0", tk.END)

        patient_symptoms = [s for s, v in self.vars.items() if v.get() == 1]

        scores = {}
        for disease, dsymptoms in self.knowledge_base.items():
            matched = sum(1 for s in patient_symptoms if s in dsymptoms)
            score = (matched / len(dsymptoms)) * 100
            scores[disease] = round(score, 1)

        best = max(scores, key=scores.get)
        max_score = scores[best]

        self.result_box.insert(tk.END, "Match Scores:\n\n")

        for disease, score in sorted(scores.items(), key=lambda x: x[1], reverse=True):
            bar = "█" * int(score // 10)
            self.result_box.insert(tk.END, f"{disease:<20} {bar:<10} {score}%\n")

        self.result_box.insert(tk.END, "\n------------------------------\n")

        if max_score == 0:
            self.result_box.insert(tk.END, "\nNo matching disease found.\n")
        elif max_score >= 60:
            self.result_box.insert(tk.END, f"\nLikely Condition: {best}\n")
            self.result_box.insert(tk.END, f"Match: {max_score}%\n")
            self.result_box.insert(tk.END, "Advice: Seek medical attention.\n")
        else:
            self.result_box.insert(tk.END, f"\nPossible Condition: {best}\n")
            self.result_box.insert(tk.END, f"Match: {max_score}%\n")
            self.result_box.insert(tk.END, "Advice: Rest and monitor symptoms.\n")


# --------- MAIN --------- #
if __name__ == "__main__":
    root = tk.Tk()
    app = MedicalExpertSystemUI(root)
    root.mainloop()