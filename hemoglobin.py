gender = input("Enter Gender: ").lower()
age = int(input("Enter Age: "))
hb = float(input("Enter Hb level: "))

# MALE
if gender == "male":

    if age >= 12 and age <= 18:

        if hb >= 13.0 and hb <= 16.0:
            print("Normal Hemoglobin level")
            print("\nSuggestion Food:")
            print("Fruits, vegetables, eggs, milk, nuts")

        elif hb < 13.0:
            print("Low Hemoglobin level")
            print("\nSuggestion Food:")
            print("Spinach, beetroot, dates, pomegranate, iron-rich foods")

        else:
            print("High Hemoglobin level")
            print("\nSuggestion Food:")
            print("Water, fruits, vegetables, avoid iron-rich foods")

    elif age > 18:

        if hb >= 13.5 and hb <= 17.5:
            print("Normal Hemoglobin level")
            print("\nSuggestion Food:")
            print("Balanced diet, fruits, vegetables, protein foods")

        elif hb < 13.5:
            print("Low Hemoglobin level")
            print("\nSuggestion Food:")
            print("Spinach, beetroot, dates, pomegranate, iron-rich foods")

        else:
            print("High Hemoglobin level")
            print("\nSuggestion Food:")
            print("Water, fruits, vegetables, avoid iron-rich foods")

    else:
        print("Age below 12 not included")


# FEMALE
elif gender == "female":

    if age >= 12 and age <= 18:

        if hb >= 12.0 and hb <= 16.0:
            print("Normal Hemoglobin level")
            print("\nSuggestion Food:")
            print("Healthy foods, fruits, vegetables, enough water")

        elif hb < 12.0:
            print("Low Hemoglobin level")
            print("\nSuggestion Food:")
            print("Spinach, beetroot, dates, pomegranate, iron-rich foods")

        else:
            print("High Hemoglobin level")
            print("\nSuggestion Food:")
            print("Water, fruits, vegetables, avoid iron-rich foods")

    elif age > 18:

        if hb >= 12.1 and hb <= 15.1:
            print("Normal Hemoglobin level")
            print("\nSuggestion Food:")
            print("Balanced diet, fruits, vegetables, nuts")

        elif hb < 12.1:
            print("Low Hemoglobin level")
            print("\nSuggestion Food:")
            print("Spinach, beetroot, dates, pomegranate, iron-rich foods")

        else:
            print("High Hemoglobin level")
            print("\nSuggestion Food:")
            print("Water, fruits, vegetables, avoid iron-rich foods")

    else:
        print("Age below 12 not included")

else:
    print("Invalid")