import json
import difflib
import tkinter as tk
from tkinter import messagebox

# ----data ---- #
def load_conditions():
    with open("conditions.json", "r") as file:
        return json.load(file)

def get_all_symptoms(conditions):
    all_symptoms = set()
    for symptoms in conditions.values():
        for s in symptoms:
            all_symptoms.add(s)
    return list(all_symptoms)

def suggest_symptoms(user_symptoms, all_symptoms):
    suggestions = []
    for symptom in user_symptoms:
        match = difflib.get_close_matches(symptom, all_symptoms, n=1, cutoff=0.6)
        if match:
            suggestions.append(match[0])
        else:
            suggestions.append(symptom)
    return suggestions

def find_conditions(symptoms, conditions):
    results = {}
    for disease, disease_symptoms in conditions.items():
        match_count = 0

        for symptom in symptoms:
            if symptom in disease_symptoms:
                match_count += 1

        if match_count >= 2:
            total = len(disease_symptoms)
            confidence = (match_count / total) * 100
            results[disease] = round(confidence, 2)

    return results

# ----logic --- #
def check_symptoms():
    user_input = entry.get()

    if not user_input:
        messagebox.showwarning("Input Error", "Please enter symptoms.")
        return

    symptoms = [s.strip() for s in user_input.lower().split(",")]
    corrected = suggest_symptoms(symptoms, all_symptoms)

    result_box.config(state="normal")
    result_box.delete(1.0, tk.END)

    if symptoms != corrected:
        result_box.insert(tk.END, f"Did you mean: {', '.join(corrected)}\n\n")

    results = find_conditions(corrected, conditions)

    if not results:
        result_box.insert(tk.END, "No matching conditions found.\n")
    else:
        result_box.insert(tk.END, "Possible Conditions:\n\n")

        sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)

        for disease, score in sorted_results:
            result_box.insert(tk.END, f"• {disease} ({score}% match)\n")

    result_box.insert(tk.END, "\nNot a medical diagnosis.\nConsult a doctor.")
    result_box.config(state="disabled")

# --- GUI --- #
conditions = load_conditions()
all_symptoms = get_all_symptoms(conditions)

root = tk.Tk()
root.title("MediCheck")
root.geometry("500x550")
root.configure(bg="#1e1e2f")

# Title
tk.Label(root, text="MediCheck", font=("Helvetica", 20, "bold"),
         fg="white", bg="#1e1e2f").pack(pady=10)

tk.Label(root, text="Enter symptoms (comma separated)",
         fg="#cfcfcf", bg="#1e1e2f").pack()

# Input box
entry = tk.Entry(root, width=40, font=("Helvetica", 12))
entry.pack(pady=10)

# Button
tk.Button(root, text="Check Symptoms",
          command=check_symptoms,
          bg="#4CAF50", fg="white",
          font=("Helvetica", 12, "bold"),
          padx=10, pady=5).pack(pady=10)

# Output box
result_box = tk.Text(root, height=18, width=55,
                     bg="#2b2b3c", fg="white",
                     font=("Consolas", 10))
result_box.pack(pady=10)
result_box.config(state="disabled")

root.mainloop()