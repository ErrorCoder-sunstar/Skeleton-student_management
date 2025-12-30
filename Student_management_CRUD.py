Details = [] # check for the indentation issue 

print("Welcome this Ben's Student Management System")

while True:
   
    print("1. Add New Student Detail")
    print("2. View Student Details")
    print("3. Update the Student Details")
    print("4. Delete a Student Data")
    print("5. Exit The Application")
   
    Choice = int(input("Enter Your Choice:"))
   
    if Choice == 1:
       
        while True:
           
            print("Add The details of a New Student")
            student_name = input("Enter the student name:")
            student_id = int(input("Enter the student id:"))
            student_age = int(input("Enter the age of the student:"))
           
            duplicate = False
           
            for student in Details:
                if student['id'] == student_id:
                    duplicate = True
                    break
               
            if duplicate:
                print("Error details already present")
               
            else:
                student = {
                'name':student_name,
                'id':student_id,
                'age':student_age
                }
                Details.append(student)
                print("Added Successfully")
                #print(Details)
               
            choise = input("enter more details Y/N:")
       
            if choise == "N":
                print("Thank You")
                break
        else:
            continue
       
    elif Choice == 2:
       
        while True:
            print("View the details of Existing Students")
       
            if not Details:
                print("Error There is no Students details to be displayed")
       
            else:
                search_id = int(input("Enter the Student ID :"))
           
                for student in Details:
                   
                    if student['id'] == search_id:
                        print("Details of The student found")
                        print(f"The Name of the student is {student['name']}\n")
                        print(f"The ID of the student is {student['id']}\n")
                        print(f"The Age of the student is {student['age']}\n")
                       
                    else:
                        print("The given Student ID is Invalid")
                       
            choise = input("Want more Students Details Y/N:")
       
            if choise == "N":
                print("Thank You")
                break
           
   

    elif Choice == 3:
        print("Update the Existing student details uning their Student ID")
        stop = False
        while not stop:
            if not Details:
                print("Error There is no Students details to be displayed")
            else:
                 update_id = int(input("Enter the Student ID for data updating:"))
                 
            for student in Details:
               
                if student['id'] == update_id:
                    print("Details of The student found")
                    print(f"1.The Name of the student is {student['name']}\n")
                    print(f"2.The ID of the student is {student['id']}\n")
                    print(f"3.The Age of the student is {student['age']}\n")

                select = int(input("Which one you need to change ( 1/2/3):"))
                if select == 1:
                    new_name = input("Enter the new Name:")
                    if new_name:
                        student['name'] = new_name
                        print("Updated Name Successfully")
                    else:
                        print("Error in Updating")

                    choice = input("Still want to update (Y/N ):")
                    if choice == 'N':
                        stop = True
                        print("Menu")
                        break
                    else:
                        continue

                elif select == 2:  # getting error here for indent
                    new_id = int(input("Enter the new ID:"))
                    if new_id:
                        student['id'] = new_id
                        print("Updated the ID Successfully")
                    else:
                        print("Error in Updating")

                    choice = input("Still want to update(Y/N):")
                    if choice == 'N':
                        stop = True
                        print("Menu")
                        break
                    else:
                        continue

                elif select == 3:
                    new_age = int(input("Enter the new age:"))
                    if new_age:
                        student['age'] = new_age
                        print("Updated the Age Successfully")
                    else:
                        print("Error in updating")

                    choice = input("Still wat to update (Y/N)")
                    if choice == 'N':
                        stop = True
                        print("Menu")
                        break
                    else:
                        continue


   
    elif Choice == 4:
        print("Please make sure that your giving the correct student id for deleting from the base")
       
        delete_id = int(input("Enter the Student ID :"))
       
        for students in Details:
           
            if student['id'] == delete_id:
                Details.remove(student)
                print("Successfully Deleted the data")
               
                choice=input("Still you want to delete any others Data (Y/N):")
               
                if choice == 'N':
                    print("Menu")
                    break
                else:
                    continue
               
    elif Choice == 5:
        print("Thank you for the using our Sunstar's Management system")
        break

