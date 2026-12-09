# Accept marks for three subjects from the user
math = float(input("Enter Mathematics marks: "))
python_marks = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

# Calculate total and average marks
total = math + python_marks + chemistry
average = total / 3

# Assign grade based on average
if average >= 80:
    grade = "Grade A"
elif average >= 60:
    grade = "Grade B"
else:
    grade = "Grade C"

# Display results
print(f"\nTotal Marks: {total}")
print(f"Average Marks: {average:.2f}")
print(f"Grade: {grade}")
