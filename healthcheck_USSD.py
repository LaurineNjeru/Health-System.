#Welcome Title
print("Welcome to the HealthCheck USSD Service.")
print("........................................")

#Symptoms Options
print("Symptoms Options:")
print("1. Fever,Headache,and Fatigue.")
print("2. Cough,sore throat,and Chest Pain.")
print("3. Stomach Pain,Diarrhea,and Nausea.")
print("4. Joint Pain,Skin Rash,and Red Eyes.")

symptom_choice=input("Select your Symptoms (1-4): ")

if symptom_choice=="1":
    print("\nPossible Diseases:")
    print("Malaria.")
    print("Typhoid Fever.")
    print("Influenza.")

elif symptom_choice=="2":
    print("\nPossible Diseases:")
    print("Common Cold.")
    print("COVID-19.")
    print("Pneumonia.")

elif symptom_choice=="3":
    print("\nPossible Diseases:")
    print("Food Poisoning.")
    print("Gastroenteritis.")
    print("Cholera.")

elif symptom_choice=="4":
    print("\nPossible Diseases:")
    print("Dengue Fever.")
    print("Chikungunya.")
    print("Allergic Reaction.")

else:
    print("\n Invalid Choice.Please select between 1 and 4.")
    print("\nThank You For Using HealthCheck USSD Service.Stay Healthy!")