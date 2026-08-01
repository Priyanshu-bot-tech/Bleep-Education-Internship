mathMarks=int(input("Enter your marks in Mathematics:"))
socialStudiesMarks=int(input("Enter your marks in Social Studies:"))
scienceMarks=int(input("Enter your marks in Science:"))
englishMarks=int(input("Enter your marks in English:"))
hindiMarks=int(input("Enter your marks in Hindi:"))

totalMarks= mathMarks + socialStudiesMarks + scienceMarks + englishMarks + hindiMarks
percentage= (totalMarks/500)*100
def grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"

print("Total Marks:", totalMarks)
print("Percentage:", percentage)
print("Grade:", grade(percentage))