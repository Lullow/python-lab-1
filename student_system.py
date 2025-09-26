students = [
    {"name": "Tobias Fors", "email": "tobias.fors@yh.nackademin.se", "age": 30,  "student_id": 11230, "grades": {"Pythonprogrammering 1": 1, "Databasteknik": 4}},
    {"name": "Karin Börjell", "email": "karin.borjell@yh.nackademin.se", "age": 32,  "student_id": 11231, "grades": {"Pythonprogrammering 1": 1, "Pythonprogrammering 2": 3}},
    {"name": "Daniel Eliasson", "age": 29,  "email": "daniel.eliasson@yh.nackademin.se", "student_id": 11233, "grades": {"Pythonprogrammering 1": 1, "Affärsmannaskap": 2}},
    {"name": "Magdalena Andersson", "age": 50,  "email": "magdalena.andersson@yh.nackademin.se", "student_id": 11234, "grades": {"Pythonprogrammering 1": 1, "Webbramverk inom python": 5}},
]

#students = dict(students, ) # Creates a new dictionary from students and new key-value pairs can now be added - is this right? - NO - ERASE THOUGHT?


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
    while True:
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
Select student [number] to veiw details.
[q] Go back.
""").lower()

        if user_choice == "q":
            print("Returning to main menu")
            return None # Returns to main loop [FIX MORE THERE!]

        if user_choice.isdigit(): # Checks if user input is between 0-9
            index = int(user_choice) # Create variable and converts input to int
            if 0 <= index < len(students): # Checks if user input is within the range of student list (THIS LISTS THE LAST STUDENT EVEN IF INDEX IS GREATER THAN DICT - FIX)
                student = students[index] # Create variable to hold students index
                student_sub_menu(students[index]) # Create submenu to make it this function cleaner | use index to allow user to pull out the specific student in the dictionary
            else:
                print("Invalid student number") # Basic error handling (FIX?)
        else:
            print("Invalid output") # Basic error handling (FIX?)



# Student submenu (allow user to make choices in here)
def student_sub_menu(student):
    while True:
        print(
f"""\nViewing student:
Name: {student['name']}
ID: {student['student_id']}

Select choice:
[q] Go back.
[0] Show summary of grades.
[1] List personal information.
""")

        choice = input("")
        if choice == "q".lower():
            break # Exits the while loop and returns to pre-submenu (MABY FIX THIS?)
        elif choice == "0":
            for course, grade in student['grades'].items(): # Itirate through grades in dictinoary, use items method to get the value for grades               
                print(f"Course: {course} - Grades: {grade}")
            input("\npress 'Enter' to continue: ") # Input used to allow user to press enter to continue
        elif choice == "1":
            print("Vewing personal information: ")
            print(f"Name: {student['name']}")
            print(f"ID: {student['student_id']}")
            print(f"Email: {student['email']}")
            print(f"Age: {student['age']}")
            input("\npress 'Enter' to continue: ") # Input used to allow user to press enter to continue
        else:
            print("Invalid input - please select from the choices above") # Basic error handling (FIX?)


    #while true loop
    #show students
    #show menu
    #if statements
    #elif
    #else
    #for loops
    # ALL ABOVE USED? NEED ANYTHING ELSE? - YES 






# Menu for adding students to students dictionary - UNDER CONSTRUCTION
def add_menu(students):
    while True:
        user_input = input("""
---------------------------------------
Menu for adding student to registry.
---------------------------------------
Press 'q' to go return to main menu.
Or press '0' to add student: 
---------------------------------------
""")

        if user_input == "q":
            print("Returning to main menu.")
            return None

        elif user_input == "0":
            print("Enter the following information about student: ")
            name = input('Enter name: ') # Stores name in variable
            email = input('Enter email: ')                # FIX SO ATLEAST @ /. COM/SE etc is valid
            age = int(input('Enter age: '))               # CAUSES ValueError: invalid literal for int() with base 10: 'sf' if int not entered - FIX THIS!
            student_id = int(input('Enter student ID: ')) # CAUSES ValueError: invalid literal for int() with base 10: 'sf' if int not entered - FIX THIS!
            print("Please input numbers")
            grades = input('Enter course, then grades: ') # HOW DO I FIX THIS!?!?!?!?!?!?!?!?!?!!?!?!?!?!?!?!?!?!?!!?!?!?!?!?!?!?!?!?!
    
            new_student = { # Creates a new dictionary
                "name": name, # Key gets assigned from previous variable
                "email": email,
                "age": age,
                "student_id": student_id,
                "grades": grades # ----------------- FIX THIS ---------------------- HOW? CAUSES ERROR WHEN PRITING OUT STUDENT INFORMATION
            }
            students.append(new_student)
            print(f"Student {name} added")
            input("\npress 'Enter' to continue: ")
        else:
            print("Invalid input, please choose from 'q' or '0'")    



        # new_student = {
        # "name": name,
        # "email": email,
        # "age": age,
        # "student_id": student_id,
        # "grades": grades {} ???????????????? IS THIS THE WAY TO FIX? 
        # }
        # students.append(new_student)


    # print("To add student please presse  ")
    # print("Please enter all the information about student: 'name', 'email', 'age', 'student_id(5 numbers)', 'grades:('course and grade')('course and grade'))'") # {"Pythonprogrammering 1": 1, "Databasteknik": 4}}
    # user_input = "":
    #     if user_input


def value_error(): # SHOULD I FIX A FUNCTION FOR ERRORHANDLING? TRY/EXPECT?
    pass


# Menu for adding students to students dictionary - UNDER CONSTRUCTION
def remove_student_menu():
    pass


print("\nWelcome to the student portal")


while True:
    # Print main menu (SHOWS AFTER SHOWING STUDENTS ---- FIX THIS)
    # MABY IF-STATEMENT WITH q TO QUIT?
    main_menu()   # Should it be here? 
    user_choice = input("Please select from the choices above: ")

    # Catch all inputs that's not in menu choices
    if user_choice not in ["0", "1", "2", "q"]:
        print("Invalid input")                         # FIX THIS - HOW? 
        continue
    
    # Enter student menu
    elif user_choice == "0":
        student_menu(students)
        
    elif user_choice == "1":
        add_menu(students)

# NEXT: - Q TO QUIT PROGRAM (mainmenu) - 
# FIX SO LIST STUDENTS DONT SHOW THE LAST STUDENT WHEN PRESSING AN INDEX THAT IS GREATER THAN THE DIC INDEX (USE <= and fix with try exept (IndexError: list index out of range)
# 
# except ValueError:
#     print("Please enter a valid number
#     continue
# except IndexError:
#     print(f"Invalid student number. Choose between 0 and {len(students)-1}.")
#     continue


    # elif user_choice == "2":
    #     pass

    # else:
    #     print("Program shutting down.")
    #     break


        # DONT REMOVE - USEFUL TO REMEBER

        # print("Students in registry:")
        # for student in (students):
        #     print(f"Name: {student['name']} Student_ID: {student['student_id']}")





# RIP THIS CODE - DIDN'T READ INSTRUCTIONS CLEAR  !!!!!!!! DO NOT REMOVE !!!!!!!!!!! THIS IS NOT USEFULL ANYMORE?

    # if user_choice == "q":
    #     return None # Returns to main loop [FIX MORE THERE!] --------- FIX SO IT DON'T RETURN NONE IN TERMINAL.. (HOW?)

    # if user_choice.isdigit(): # Checks if user input is between 0-9
    #     index = int(user_choice) 
    #     if 0 <= index < len(students): # Checks if user input is within the range of student list
    #         student = students[index]
    #         print(f"Viewing student: {student['name']}")
    #         print(f"Email: {student['email']}")
    #         print(f"Age: {student['age']}")
    #         print(f"ID: {student['student_id']}")
    #         for orientation, grade in student['grades'].items():
    #             print(f"Oriantaion: {orientation}")
    #     else:
    #         print("Invalid student number")
    # else:
    #     return None # Returns to main loop [FIX MORE THERE!]