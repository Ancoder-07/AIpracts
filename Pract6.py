import time
import os
# ---- Styling Class for Colored Terminal Output ----
class Style:
    HEADER = '\033[95m'
    BLUE   = '\033[94m'
    CYAN   = '\033[96m'
    GREEN  = '\033[92m'
    YELLOW = '\033[93m'
    RED    = '\033[91m'
    BOLD   = '\033[1m'
    RESET  = '\033[0m'
# ---- Medical Expert System Class ----
class MedicalExpertSystem:
    def __init__(self):
        # KNOWLEDGE BASE: diseases mapped to their symptoms
        self.knowledge_base = {
            "Common Cold":      ["cough", "runny_nose", "sneezing", "sore_throat", "mild_fever"],
            "Influenza (Flu)":  ["high_fever", "chills", "body_ache", "headache", "fatigue"],
            "COVID-19":         ["fever", "dry_cough", "loss_of_taste_or_smell", "difficulty_breathing", "tiredness"],
            "Food Poisoning":   ["nausea", "vomiting", "diarrhea", "abdominal_pain", "mild_fever"],
            "Dengue":           ["high_fever", "severe_headache", "pain_behind_eyes", "joint_pain", "skin_rash"]
        }
        self.patient_symptoms = []

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    def print_header(self):
        self.clear_screen()
        print(f"{Style.CYAN}{Style.BOLD}")
        print(f"{Style.RESET}")
        print(f"{Style.YELLOW}Instructions:{Style.RESET} Answer the following symptom checks carefully.")
        print("-" * 60 + "\n")

    def get_all_unique_symptoms(self):
        """Collect all unique symptoms from the knowledge base."""
        all_symptoms = set()
        for symptoms in self.knowledge_base.values():
            all_symptoms.update(symptoms)
        return sorted(list(all_symptoms))
    def ask_questions(self):
        """USER INTERFACE: Ask the user about each symptom."""
        self.print_header()
        symptoms = self.get_all_unique_symptoms()

        for symptom in symptoms:
            formatted = symptom.replace("_", " ").title()
            while True:
                response = input(
                    f"  {Style.BLUE}❯{Style.RESET} Do you have "
                    f"{Style.BOLD}{formatted}{Style.RESET}? (y/n): "
                ).lower().strip()

                if response in ['y', 'yes']:
                    self.patient_symptoms.append(symptom)
                    break
                elif response in ['n', 'no']:
                    break
                else:
                    print(f"  {Style.RED}[!] Invalid input. Please type 'y' or 'n'.{Style.RESET}")

    def simulate_processing(self):
        """Animated processing indicator."""
        print(f"\n{Style.YELLOW}⚙  Analyzing symptoms", end="")
        for _ in range(4):
            time.sleep(0.4)
            print(f"{Style.YELLOW}.{Style.RESET}", end="", flush=True)
        print("\n")
    def diagnose(self):
        """
        INFERENCE ENGINE (Forward Chaining):
        Match patient symptoms against knowledge base and calculate scores.
        """
        self.simulate_processing()
        diagnosis_scores = {}

        for disease, disease_symptoms in self.knowledge_base.items():
            matched = sum(1 for sym in self.patient_symptoms if sym in disease_symptoms)
            total   = len(disease_symptoms)
            score   = (matched / total) * 100
            diagnosis_scores[disease] = round(score, 1)

        # Select the disease with the maximum matching score
        likely_disease = max(diagnosis_scores, key=diagnosis_scores.get)
        max_score      = diagnosis_scores[likely_disease]

        self.display_results(likely_disease, max_score, diagnosis_scores)

    def display_results(self, likely_disease, max_score, all_scores):
        """Display the final diagnosis report."""
        print(f"{Style.GREEN}{Style.BOLD}")
        print(Style.RESET)

        # Show all scores for transparency
        print(f"  {Style.CYAN}Match Scores for All Diseases:{Style.RESET}")
        for disease, score in sorted(all_scores.items(), key=lambda x: x[1], reverse=True):
            bar = "█" * int(score // 10)
            print(f"    {disease:<22} {bar:<10} {score:.1f}%")
        print("-" * 60)

        # Final diagnosis
        if max_score == 0:
            print(f"\n  {Style.BOLD}Condition :{Style.RESET} No matching disease found.")
            print(f"  {Style.BOLD}Match     :{Style.RESET} 0.0%")
            print(f"  {Style.GREEN}Advice    :{Style.RESET} Please consult a doctor if you feel unwell.")

        elif max_score >= 60:
            print(f"\n  {Style.BOLD}Condition :{Style.RESET} {Style.RED}{Style.BOLD}{likely_disease}{Style.RESET}")
            print(f"  {Style.BOLD}Match     :{Style.RESET} {Style.RED}{max_score:.1f}%{Style.RESET}")
            print(f"  {Style.YELLOW}Advice    :{Style.RESET} Please seek medical attention immediately.")

        else:
            print(f"\n  {Style.BOLD}Condition :{Style.RESET} {Style.CYAN}{Style.BOLD}{likely_disease}{Style.RESET}")
            print(f"  {Style.BOLD}Match     :{Style.RESET} {Style.CYAN}{max_score:.1f}%{Style.RESET}")
            print(f"  {Style.BLUE}Advice    :{Style.RESET} Rest and stay hydrated. Consult a doctor if symptoms worsen.")

        print("\n" + "-" * 60)
        print(f"  {Style.YELLOW}⚠  Disclaimer: This is a preliminary AI-based diagnosis.")
        print(f"     Always consult a certified medical professional.{Style.RESET}\n")

if __name__ == "__main__":
    try:
        system = MedicalExpertSystem()
        system.ask_questions()
        system.diagnose()
    except KeyboardInterrupt:
        print(f"\n\n{Style.RED}[!] System terminated by user.{Style.RESET}\n")
