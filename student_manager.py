while True:

    print("\n1-Add course\n2-Show courses\n3-Delete student\n4-Delete course\n5-Delete all student\n6-Exit")
    choice=input("Enter your choice:")

    if choice=="1":
        full_name=input("Enter full name:")
        course=input("Enter course you took:")

        student_no=input("Enter student number:")
        with open("student.txt","r") as file:
            data=file.read()
        if "student no:"+student_no in data:
            print("This student number is already registered...")
            continue

        department=input("Enter your department:")
        class_year=input("Enter your class year:")

        midterm_grade=float(input("Enter your midterm grade:"))
        if midterm_grade<0 or midterm_grade>100:
            print("Midterm grade must be between 0-100...")
            continue
        final_grade=float(input("Final notunu gir:"))
        if final_grade<0 or final_grade>100:
            print("Final grade must be between 0-100...")
            continue
        average=(midterm_grade*0.4)+(final_grade*0.6)
        
        match average:
            case x if x<35:
                letter_grade="FF"
                status="Failed"
            case x if x<45:
                letter_grade="DD"
                status="Passed"
            case x if x<55:
                letter_grade="DC"
                status="Passed"
            case x if x<70:
                letter_grade="CC"
                status="Passed"
            case x if x<85:
                letter_grade="BB"
                status="Passed"
            case x if x<100:
                letter_grade="AA"
                status="Passed"
            case _:
                letter_grade="Invalid grade..."
                status="Unknown..."

        with open("student.txt", "a") as file:
                file.write(
                     "\n"+"name: "+full_name+"\n"+
                     "course: "+course+"\n"+
                     "midterm grade: "+str(midterm_grade)+"\n"+
                     "final grade: "+str(final_grade)+"\n"+
                     "student no:"+student_no+"\n"+
                     "department/class year:"+department+"/"+str(class_year)+"\n"+
                     "average: "+str(average)+" "+str(letter_grade)+" "+status)

    elif choice=="2":
        with open("student.txt","r") as file:
             print("Student information:")
             print(file.read())
    
    elif choice=="3":
        delete_student_no=input("Enter student number to delete:")

        with open("student.txt","r") as file:
            lines=file.readlines()
        
        new_lines=[]
        student_found=False
        
        for line in lines:
            if "student no:"+delete_student_no in line:
                student_found=True
                continue
            new_lines.append(line)
        
        with open("student.txt","w") as file:
            file.writelines(new_lines)
        
        if student_found:
            print("Student deleted...")
        else:
            print("Student not found...")

    elif choice=="4":
        delete_student_no=input("Enter student number to delete:")
        delete_course=input("Enter course to delete:")

        with open("student.txt","r") as file:
            lines=file.readlines()
        
        new_lines=[]
        student_found=False
        course_found=False

        i=0
        while i<len(lines):
            if "student no:"+delete_student_no in lines[i]:
                student_found=True

                if i-4>=0 and "course:"+delete_course in lines[i-4]:
                    course_found=True
                    i+=3
                    continue
            
            new_lines.append(lines[i])
            i+=1

        with open("student.txt","w") as file:
            file.writelines(new_lines)

        if not student_found:
            print("Student not found...")
        elif not course_found:
            print("This student does not have such a course...")
        else:
            print("Course deleted....")

    elif choice=="5":
        with open("student.txt","w") as file:
            file.write("")
        
        print("All student deleted...")

    elif choice=="6":
        break

    else:
        print("Wrong choice...")  