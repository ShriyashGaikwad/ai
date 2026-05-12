def medical_expert_system():
    print("--- Medical Diagnosis Expert System ---")
    print("Please answer with 'y' for Yes and 'n' for No.\n")

    # 1. User Interface / Data Acquisition
    fever = input("Do you have a fever? ").lower() == 'y'
    cough = input("Do you have a cough? ").lower() == 'y'
    sore_throat = input("Do you have a sore throat? ").lower() == 'y'
    fatigue = input("Do you feel unusually tired? ").lower() == 'y'
    headache = input("Do you have a headache? ").lower() == 'y'

    print("\n--- Diagnosis Result ---")
    
    # 2. Inference Engine (Rule-based logic)
    if fever and cough and fatigue and headache:
        print("Diagnosis: High probability of Influenza (Flu).")
        print("Advice: Rest, stay hydrated, and consult a doctor if symptoms worsen.")
        
    elif fever and cough and sore_throat:
        print("Diagnosis: Likely a Common Cold or Strep Throat.")
        print("Advice: Gargle with salt water and monitor your temperature.")
        
    elif fever and not cough:
        print("Diagnosis: Possible Viral Infection.")
        print("Advice: Monitor for other symptoms and rest.")
        
    elif not fever and cough:
        print("Diagnosis: Could be related to Allergies or mild Bronchitis.")
        print("Advice: Avoid dust/smoke and see if symptoms persist.")
        
    else:
        print("Diagnosis: No significant illness detected based on these symptoms.")
        print("Advice: Keep maintaining good hygiene!")

# Run the expert system
if __name__ == "__main__":
    medical_expert_system()