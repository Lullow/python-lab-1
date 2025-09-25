students = [
    {"name": "Tobias Fors", "email": "tobias.fors@yh.nackademin.se", "age": 30,  "student_id": 11230, "grades": {"Pythonprogrammering 1": 1, "Databasteknik": 4}},
    {"name": "Karin Börjell", "email": "karin.borjell@yh.nackademin.se", "age": 32,  "student_id": 11231, "grades": {"Pythonprogrammering 1": 1, "Pythonprogrammering 2": 3}},
    {"name": "Daniel Eliasson", "age": 29,  "email": "daniel.eliasson@yh.nackademin.se", "student_id": 11233, "grades": {"Pythonprogrammering 1": 1, "Affärsmannaskap": 2}},
    {"name": "Magdalena Andersson", "age": 50,  "email": "magdalena.andersson@yh.nackademin.se", "student_id": 11234, "grades": {"Pythonprogrammering 1": 1, "Webbramverk inom python": 5}},
]

# Main menu ~ Duuh.. 
def main_menu():
    print(
"""
--------------------------------------------------
Menu choices:
--------------------------------------------------
Press [q] to Exit.
Press [0] to list all students from the registry.
Press [1] to add a student to the registry.
Press [2] to remove a student from the registry.
--------------------------------------------------
""")


# Menu for looking up student information
def student_menu(students):
    print(
"""
--------------------------------------------------
Student in registry:
--------------------------------------------------
""")
    for i, student in enumerate(students): # Creates an index for the students
        print(f"[{i}]: Name: {student['name']} - Student_ID: {student['student_id']}") # Prints out student name and ID, also shows their dictionary index

    user_choice = input(
"""
What would you like to do:
Select student [number] to veiw student details.
[q] Go back.
""")
    if user_choice == "q":
        return None # Returns to main loop [FIX MORE THERE!]
# <<<<<<<<<<<<<<<<<HOW TO CHANGE THIS SO IT ONLY SHOWS NAME/ID - BUILD WHILE LOOP HERE? MULTIPLE USERCHOICES INCOMING>>>>>>>>>>>>>>>>>>>>>>>>>
    if user_choice.isdigit(): # Checks if user input is between 0-9
        index = int(user_choice) 
        if 0 <= index < len(students): # Checks if user input is within the range of student list
            student = students[index]
            print("Viewing student:")
            print(f"Viewing student: {student['name']}")
            print(f"ID: {student['student_id']}")
        else:
            print("Invalid student number")
    else:
        return None # Returns to main loop [FIX MORE THERE!]


# Menu for adding students to students dictionary - UNDER CONSTRUCTION
def add_menu():
    pass

# Menu for adding students to students dictionary - UNDER CONSTRUCTION
def remove_student_menu():
    pass


print("\nWelcome to the student portal")

while True:
    # Print main menu (SHOWS AFTER SHOWING STUDENTS ---- FIX THIS)
    main_menu()   # Should it be here? 
    user_choice = input("Please select from the choices above: ")

    # Catch all inputs that's not in menu choices
    if user_choice not in ["0", "1", "2", "q"]:
        print("Invalid input")                         # FIX THIS - HOW? 
        continue
    
    # Enter student menu
    elif user_choice == "0":
        student_menu(students)
        

        # DONT REMOVE TO REMEBER
        # print("Students in registry:")
        # for student in (students):
        #     print(f"Name: {student['name']} Student_ID: {student['student_id']}")





    # elif user_choice == "1":
    #     pass

    # elif user_choice == "2":
    #     pass

    # else:
    #     print("Program shutting down.")
    #     break



# RIP THIS CODE - DIDN'T READ INSTRUCTIONS CLEAR  !!!!!!!! DO NOT REMOVE !!!!!!!!!!! 
"""
    if user_choice == "q":
        return None # Returns to main loop [FIX MORE THERE!] --------- FIX SO IT DON'T RETURN NONE IN TERMINAL.. (HOW?)

    if user_choice.isdigit(): # Checks if user input is between 0-9
        index = int(user_choice) 
        if 0 <= index < len(students): # Checks if user input is within the range of student list
            student = students[index]
            print(f"Viewing student: {student['name']}")
            print(f"Email: {student['email']}")
            print(f"Age: {student['age']}")
            print(f"ID: {student['student_id']}")
            for orientation, grade in student['grades'].items():
                print(f"Oriantaion: {orientation}")
        else:
            print("Invalid student number")
    else:
        return None # Returns to main loop [FIX MORE THERE!]"""