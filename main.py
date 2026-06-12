import pandas as pd
import os


FILE = "students.csv"


# Load Data
def load_data():
    if os.path.exists(FILE):
        return pd.read_csv(FILE)
    else:
        return pd.DataFrame(columns=[
            "Student_ID","Name","Class",
            "Math","English","Science"
        ])


# Save Data
def save_data(df):
    df.to_csv(FILE, index=False)


# Calculate Performance
def calculate(df):

    df["Total"] = df[["Math","English","Science"]].sum(axis=1)

    df["Average"] = df["Total"] / 3

    df["Percentage"] = (df["Total"] / 300) * 100


    def grade(x):
        if x >= 80:
            return "A"
        elif x >= 60:
            return "B"
        elif x >= 40:
            return "C"
        else:
            return "Fail"


    df["Grade"] = df["Percentage"].apply(grade)

    return df



# Add Student
def add_student(df):

    sid = int(input("Student ID: "))
    name = input("Name: ")
    cls = input("Class: ")

    math = int(input("Math marks: "))
    eng = int(input("English marks: "))
    sci = int(input("Science marks: "))


    new = {
        "Student_ID":sid,
        "Name":name,
        "Class":cls,
        "Math":math,
        "English":eng,
        "Science":sci
    }


    df.loc[len(df)] = new

    save_data(df)

    print("Student Added")



# View Students
def view_students(df):

    df = calculate(df)

    print(df)



# Update Marks
def update_marks(df):

    sid=int(input("Enter Student ID: "))

    if sid in df.Student_ID.values:

        index=df.index[df.Student_ID==sid][0]

        df.loc[index,"Math"]=int(input("New Math marks: "))
        df.loc[index,"English"]=int(input("New English marks: "))
        df.loc[index,"Science"]=int(input("New Science marks: "))


        save_data(df)

        print("Updated")

    else:
        print("Student not found")



# Delete Student
def delete_student(df):

    sid=int(input("Student ID: "))

    df=df[df.Student_ID != sid]

    save_data(df)

    print("Deleted")



# Analytics
def analytics(df):

    df=calculate(df)

    print("\nTop Students")
    print(df.sort_values(
        "Percentage",
        ascending=False
    ).head())


    print("\nWeak Students")

    print(
        df[df.Percentage < 40]
    )


    print("\nSubject Average")

    print(
        df[["Math","English","Science"]].mean()
    )


    print("\nClass Performance")

    print(
        df.groupby("Class")["Percentage"].mean()
    )



# Report
def report(df):

    df=calculate(df)

    df.to_csv(
        "report.csv",
        index=False
    )

    print("Report Generated")



# Main Menu

while True:

    data=load_data()


    print("""
    1 Add Student
    2 View Students
    3 Update Marks
    4 Delete Student
    5 Analytics
    6 Generate Report
    7 Exit
    """)


    choice=input("Select: ")


    if choice=="1":
        add_student(data)

    elif choice=="2":
        view_students(data)

    elif choice=="3":
        update_marks(data)

    elif choice=="4":
        delete_student(data)

    elif choice=="5":
        analytics(data)

    elif choice=="6":
        report(data)

    elif choice=="7":
        break

    else:
        print("STUDENT DOES NOT FOUND")