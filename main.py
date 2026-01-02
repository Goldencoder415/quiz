print("Welcome to the quiz!")
points = 0
Question1 = input("CAN cats taste sugar? (yes/no):").lower()
if Question1 == "yes":
   
    print("incorrect! Cats cannot taste sugar.")
else:
    print("correct.")
    points += 1

Question2 = input("DO dolphins sleep with one eye open? (yes/no):").lower()
if Question2 == "yes":
    print("correct.")
    points += 1
else:
    print("incorrect! Dolphins do sleep with one eye open.")

your_score = (points / 2) * 100
print(f"Your score is {your_score}%.")
