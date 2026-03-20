import pandas as pd 

def main():
    program()

def program():
    df = pd.read_csv(r'C:\Users\kaitl\Desktop\BYUI\Winter 2026\Applied Programming\healthcare_dataset.csv')
    print("Welcome to the Data Analysis Program!")

    program_run = True

    while (program_run):
        print("What would you like to learn about health records? ")
        print("1. What is the average age of patients? ")
        print("2. What are the most common medical conditions with homeany patients for male and female?")
        print("3. Filter for diesease.")
        print("4. Exit Program.")
        user_choice = int(input("Enter a choice: "))

        match(user_choice):
            case 1: 
                averageAge = df.groupby('Gender')['Age'].mean().sort_values(ascending= False)
                print("\n--- Average Age of Patients by Gender ---")
                for gender, age in averageAge.items():
                    print(f"  {gender}: {age:.1f} years")

            case 2: 
                counts = df.groupby(['Gender', 'Medical Condition']).size().sort_values(ascending= False)
                print("\n--- Most Common Medical Conditions by Gender ---")
                for (gender, condition), count in counts.items():
                    print(f"  {gender} | {condition}: {count} patients")


            case 3: 
                disease = input("What disease would you like to look at? ")
                filtered_df = df[df['Medical Condition'] == f'{disease}']

                if filtered_df.empty:
                    print(f"We have no records for {disease}. Please try again.")

                else: 
                    print(f"\n--- Average Billing Amount for {disease.title()} by Admission Type ---")
                    billing_summary = filtered_df.groupby('Admission Type')['Billing Amount'].mean().sort_values(ascending=False)
                    for admission_type, amount in billing_summary.items():
                        print(f"  {admission_type}: ${amount:,.2f}")

            case 4: 
                program_run = False
                break

            case _:
                print("Invalid choice. Please pick a number between 1-4.")

if __name__ == "__main__":
    main()
