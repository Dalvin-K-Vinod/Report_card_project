import csv
import matplotlib.pyplot as plt
import pandas as pd

class student:
    def __init__(self,name,maths,science,english):
        self.name=name
        self.mark={"Maths":int(maths),"Science":int(science),"English":int(english)}
        self.average=sum(self.mark.values())/len(self.mark)
        self.grade=self.grade()
        
    def grade(self):
        if self.average>=90:
            return"A"
        elif self.average>=80:
            return"B"
        elif self.average>=70:
            return"C"
        elif self.average<60:
            return"D"
        elif self.average>=50:
            return"E"
        else:
            return"Fail"
            
    def report(self):
        return [self.name, self.mark["Maths"], self.mark["Science"], self.mark["English"], self.average, self.grade]

while True:
    
    print("===============Student Report Card System===============")
    print("1. Add Student")
    print("2. Show All Reports")
    print("3. Load Data From CSV")
    print("4. Plot Student Marks")
    print("5. Data To Delete")
    print("5. Exit")

#adding Student with marks
    a= int(input("Enter Your Choice "))
    if a==1:
        print("====================Add Student====================")
        name=input("Enter the name of Student: ")
        maths=input("Enter the mark for Maths: ")
        science=input("Enter the mark of Science: ")
        english=input("Enter the mark of English: ")
        Student = student(name, maths, science, english)

        with open("STUDENTS_report.csv","a",newline="")as b:
            cW=csv.writer(b)
            cW.writerow(Student.report())
        print("Student details saved successfully")
        
#Show all the reports of all the students
    elif a==2:
            print("==================Show All Reports=================")
            name_to_search = input("Enter student name to search: ")

            with open("STUDENTS_report.csv", "r") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[0].lower() == name_to_search.lower():
                        print("Student found:", row)
                        break
                else:
                    print("Student not found!")

#Load Data from CSV
    elif a==3:
        print("=================Load Data from CSV================")
        load=pd.read_csv("STUDENTS_report.csv")
        print(load)


#ploting a student's marks
    elif a==4:
        print("=================Plot Student Marks================")

        name_to_search = input("Enter student name to search: ")
        with open("STUDENTS_report.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row[0].lower() == name_to_search.lower():
                    Subjects=["Maths","Science","English"]
                    marks=list(map(int,row[1:4]))
                    plt.title=(f"Marks of{row[0]}")
                    plt.bar(Subjects,marks)
                    plt.show()
                    break
            else:
                print("Student not found!")

#Delete a Row
    elif a==5:
        filename = "STUDENTS_report.csv"
        name_to_delete = input("Enter the student name to delete: ")

        rows = []

        # Read all rows
        with open(filename, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row and row[0].lower() != name_to_delete.lower():  
                    # Keep rows that don't match
                    rows.append(row)

        # Write back only the rows to keep
        with open(filename, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerows(rows)

        print(f"If '{name_to_delete}' was in the file, their record has been deleted.")
#exit
    elif a==6:
        print("========================Exit=======================")
        break
    else:
        print("================Enter a Valid Choice===============")
        print("===================================================")
