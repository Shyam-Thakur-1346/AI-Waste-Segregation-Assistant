from waste_data import waste_database

print("="*50)
print(" AI Waste Segregation Assistant ")
print("="*50)

while True:

    item = input("\nEnter Waste Item (or type exit): ").lower()

    if item == "exit":
        print("\nThank you for using AI Waste Segregation Assistant.")
        break

    if item in waste_database:
        category, advice = waste_database[item]

        print("\nClassification :", category)
        print("Suggestion     :", advice)

    else:
        print("\nItem not found.")
        print("AI Suggestion: Please check with your local recycling authority.")