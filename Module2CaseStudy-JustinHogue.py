#Justin Hogue
#Module 2 Case Study
#This program will ask the user to input a student's first name, last name, and GPA. The program will then determine if the student is on the Dean's List, Honor Roll, or neither based on their GPA. The program will continue to ask for student information until the user enters "ZZZ" as the last name.

last_name = ""

while last_name != "ZZZ":
    last_name = input("Enter the student's last name(ZZZ to quit): ")

    if last_name == "ZZZ":
        break

    first_name = input("Enter the student's first name: ")
    gpa = float(input("Enter the student's GPA: "))

    if gpa >= 3.5:
        print(f" {first_name} {last_name} has a GPA of {gpa:.2f} and is on the Dean's List.")

    elif gpa >= 3.25:
        print(f" {first_name} {last_name} has a GPA of {gpa:.2f} and is on the Honor Roll.")

    else:
        print(f" {first_name} {last_name} has a GPA of {gpa:.2f}")
        

    
