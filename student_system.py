students = [
    {"name": "Tobias Fors", "email": "tobias.fors@yh.nackademin.se", "age": 30,  "student_id": 11230, "grades": {"Pythonprogrammering 1": 1, "Databasteknik": 4}},
    {"name": "Karin Börjell", "email": "karin.borjell@yh.nackademin.se", "age": 32,  "student_id": 11231, "grades": {"Pythonprogrammering 1": 1, "Pythonprogrammering 2": 3}},
    {"name": "Daniel Eliasson", "age": 29,  "email": "daniel.eliasson@yh.nackademin.se", "student_id": 11233, "grades": {"Pythonprogrammering 1": 1, "Affärsmannaskap": 2}},
    {"name": "Magdalena Andersson", "age": 50,  "email": "magdalena.andersson@yh.nackademin.se", "student_id": 11234, "grades": {"Pythonprogrammering 1": 1, "Webbramverk inom python": 5}},
]

# Is this even right? Playing with thoughts..
student_name = students [0]
student_email = students [1]
student_age = students [2]
student_id = students [3]
#student_grades = students[4]


# Define? menu
def menu():
    print("[0] - List all students from the registry")
    print("[1] - Add a student to the registry")
    print("[2] - Remove a student from the registry")
    print("[q] - Exit")

# Prints message before menu appears. Is \n PEP 8? - #lookitup
print("Hello and welcome to the student portal.")
print("Please one of choose the following options:\n")

# Prints menu
menu()
# Howto take both int input and string input (q)?
userinput = int(input())
# Check type of userinput
print(type(userinput))


# Frankenstein under construction - don't judge (",)
'''while userinput != q:
    if userinput == 1:
        print(students[0], [5], [10], [15])
    elif userinput == 2:
        print("how do i do this part?")
    else: 
        print("Invalid option")
        break
    #expect vaule_error:
    #    print("Invalid input, please try again.")'''

# Todays lesson - practice more before writing code you don't know shit about, fool.