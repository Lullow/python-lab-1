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


# Creates a function that handles string input 
def get_int_age(prompt='Enter age: '): # Default prompt is whats displayed in terminal: "Enter age: ".
    while True:
            try:
                return int(input(prompt)) # Convert string to int and print function message
            except ValueError:
                print("You need to enter an age in numbers.")



# Creates a function that handles string input.
def get_int_id(prompt='Enter student_id: '):
    while True:
            try:
                return int(input(prompt))
            except ValueError:
                print("Student ID consists of 5 numbers.") # Just displays this message if userinput is not digits (does not check if it consists of 5 numbers).



# Creates a function with basic error handling, recives user email.
def add_email(prompt='Enter email: '):
    while True:
        email = input(prompt).capitalize() # Displays message, makes first letter uppercase.
        if "@" in email and "." in email: # Basic errorhandling - if @ or . not in email, its not valid.
            return email
        else:
            print("Your email should consist of '@' and a 'dot' (.)'")  # Continues untill user inputs "valid email address".



# Creates a funtion that only allows letters via .isalpha and spaces with .replace.
def add_name(prompt='Enter name: '):
    while True:
        name = input("Enter name: ").capitalize() 
        if not name.replace(" ", "").isalpha(): # Checks if all characters in the text are letters.
            print("Student name cannot consist of numbers, letters only.")
        else:
            return name



# Creates a funticon that to create a new dictionary that allows user to register new students (Under construction) .
def get_grades():
    while True:
        grades = {} # Creates a empty dictionary.
        add_course = input("Enter student course: ").capitalize() 
        add_grade = input("Enter student grade: ")
        grades[add_course] = add_grade # grades = key, add_course = value.

        if input == "q":
            print("Returning to add student menu.")
            break
        else:
            return grades



# Creates function for adding students to students dictionary - UNDER CONSTRUCTION (Need to do more errorhandling - no information for user if student doesn't exist).
def remove_student(students):
    while True:
        delite_user = input("Press 'q' to quit - or type in 'firstname lastname' to remove a student': ")
        
        if " " not in delite_user: # Very basic errorhandling (only checks if there is a space between first and last name).
            print("User not found.")
            continue # Continues until user types (space) (This is ment to catch firstname(space)lastname).
        break # Exits the while loop if user input is valid.


    for student in students: # Loops through list and looks for student in dictionary.
        if student['name'].lower() == delite_user.lower(): # If name found in dictionary.
            students.remove(student) # Remove student dictinonary from list.
            print(f"Student: {student['name']} removed from registry, returning to main menu")
        return None

    print(f"Could not find {delite_user} in student registry, returning to main menu.")



# Menu for looking up student information.
def student_menu(students):
    while True:
        print(
"""
--------------------------------------------------
Student in registry:
--------------------------------------------------
""")
        for i, student in enumerate(students): # Creates an index for the students.
            print(f"[{i}]: Name: {student['name']} - Student_ID: {student['student_id']}") # Prints out student name and ID, also shows their dictionary index.

        user_choice = input(
"""
What would you like to do:
Select student [number] to veiw details.
[q] Go back.
""").lower()

        if user_choice == "q":
            print("Returning to main menu")
            return None # Returns to main loop.

        if user_choice.isdigit(): # Checks if user input is between 0-9.
            index = int(user_choice) # Create variable and converts input to int.
            if 0 <= index < len(students): # Checks if user input is within the range of student list.
                student = students[index] # Create variable to hold students index.
                student_sub_menu(students[index]) # Create submenu to make it this function cleaner | use index to allow user to pull out the specific student in the dictionary.
            else:
                print("Invalid student number, select a student from their positinal number.")
        else:
            print("Invalid output.") # Basic error handling.



# Student submenu (allow user to make choices in here).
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
            break # Exits the while loop and returns to pre-submenu.
        elif choice == "0":
            for course, grade in student['grades'].items(): # Itirate through grades in dictinoary, use items method to get the value for grades.               
                print(f"Course: {course} - Grades: {grade}")
            input("\npress 'Enter' to continue: ") # Input used to allow user to press enter to continue.
        elif choice == "1":
            print("Vewing personal information: ")
            print(f"Name: {student['name']}")
            print(f"ID: {student['student_id']}")            
            print(f"Email: {student['email']}")
            print(f"Age: {student['age']}")
            input("\npress 'Enter' to continue: ") # Input used to allow user to press enter to continue.
        else:
            print("Invalid input - please select from the choices above: ")



# Menu for adding students to students dictionary - UNDER CONSTRUCTION.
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
            name = add_name()   # Calls function that "errorhandles" (only letters allowed).
            email = add_email() # Calls function that "errorhandles" (@ and . must be included).
            age = get_int_age() # Calls function that "errorhandles" (number must be typed).
            student_id = get_int_id() # Calls function that "errorhandles" (number must be typed).        
            grades = get_grades()

            new_student = { # Creates a new dictionary.
                "name": name, # Key gets assigned from previous variable.
                "email": email,
                "age": age,
                "student_id": student_id,
                "grades": grades
            }
            students.append(new_student) # Adds new student to dictionary
            print(f"Student {name} added")
            input("\npress 'Enter' to continue: ")
        else:
            print("Invalid input, please choose from 'q' or '0'")    



# Display welcome message when program starts.
print("\nWelcome to the student portal")

# Main program starts.
while True:
    user_choice = input("Please select from the choices above: ")

    if user_choice == 'q':
        break

    # Catch all inputs that's not in menu choices and display "error message".
    if user_choice not in ["0", "1", "2", "q"]:
        print("Invalid input, please choose from menu options.")
        continue
    # Enters student menu.
    elif user_choice == "0":
        student_menu(students)   
    # Enters student add menu.
    elif user_choice == "1":
        add_menu(students)
    # Enters remove student function.
    elif user_choice == "2":
        remove_student(students)


print("Program shutting down.")