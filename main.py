import json
import difflib

def load_conditions():
    with open("conditions.json", "r") as file:
        return json.load(file)

def process_input(user_input):
    symptoms = user_input.lower().split(",")
    return [s.strip() for s in symptoms]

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

def display_results(results):
    if not results:
        print("\nMediCheck: No matching conditions found.\n")
        return

    print("\nMediCheck: Possible conditions:\n")

    sorted_results = sorted(results.items(), key=lambda x: x[1], reverse=True)

    for disease, score in sorted_results:
        print(f"• {disease:<15} : {score}%")

    print("\nDisclaimer: Not a medical diagnosis. Consult a doctor.\n")

def chatbot():
    conditions = load_conditions()
    all_symptoms = get_all_symptoms(conditions)

    print("Welcome to MediCheck Assistant")
    print("Enter symptoms (comma separated) or type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("MediCheck: Take care! Stay healthy")
            break

        symptoms = process_input(user_input)
        corrected_symptoms = suggest_symptoms(symptoms, all_symptoms)

        # Show suggestions if changed
        if symptoms != corrected_symptoms:
            print(f"MediCheck: Did you mean: {', '.join(corrected_symptoms)}?")
        results = find_conditions(corrected_symptoms, conditions)
        display_results(results)

if __name__ == "__main__":
    chatbot()