import pymysql as msql
from tabulate import tabulate
from dotenv import load_dotenv
import pyautogui
import os

load_dotenv()
my_pass=os.getenv("dbpass")


conn=msql.connect(host="localhost",user="root",password=my_pass,database="hospital_management")
cur=conn.cursor()

# ---------------------------------- code for login -----------------------------

while True:
    uname=input("Enter a user name: ")
    upass=pyautogui.password(text="Enter user password",title="user login",default="",mask="*")
    cur.execute("select *from user_login where uname=%s and passwd=%s",(uname,upass))
    user=cur.fetchone()
    if user:
        print()
        print("welcome in project ",uname)
        break
    else:
        print("Invalid user name and password")

try:

# ---------------------------- code for patient --------------------------------------

    def add_patient():
        while True:
            name=input("Enter patient name: ").capitalize().strip()
            age=int(input("Enter age of the patient: "))
            gender=input("Enter gender of patient: ").capitalize().strip()
            contact=input("Enter contact number pf patient: ")

            insert_patient="INSERT INTO patient (name,age,gender,contact) values(%s,%s,%s,%s)"
            cur.execute(insert_patient,(name,age,gender,contact))
            conn.commit()  # save data permanent
            dispay_patient()

            next_patient=input("Do you add another patient yes/no: ")
            if next_patient == "no":
                break
            patient_menu()


#  ---------------------- code for display patient details --------------------

    def dispay_patient():
        cur.execute("select *from patient")
        result=cur.fetchall()

        headers=["PATIENT_ID","Name","Age","Gender","Contact"]
        print(tabulate((result),headers=headers,tablefmt="heavy_grid"))
        patient_menu()


# ------------------------- code for delete patient --------------------------

    def delete_patient():
        pid = int(input("Enter id for delete patient= "))
        delete_data = "delete from patient where pid=%s"

        cur.execute(delete_data, pid)
        print("data deleted")
        dispay_patient()
        patient_menu()

 # --------------------------- code for search patient ----------------------------

    def search_patient():
        name=input("enter name:")
        search="SELECT *FROM patient where name=%s"

        cur.execute(search,name)
        result=cur.fetchone()

        headers=["PATIENT_ID","Name","Age","Gender","Contact"]

        if result is None:
            print("id does not exists")

        else:
            print(tabulate([result],headers=headers,tablefmt="heavy_grid"))

        patient_menu()

 # ----------------------- code for patient record menu------------------------------
    def patient_menu():
        print("1 for add patient")
        print("2 fro display patient")
        print("3 for delete patient")
        print("4 for search patient")
        print("5 for  main menu")
        print("6 for assign menu")
        print("7 for doctors menu ")
        print("8 for exit from project")
        print("")

        choice=int(input("Enter your choice: "))
        if choice == 1:
            add_patient()

        elif choice == 2:
            dispay_patient()

        elif choice == 3:
            delete_patient()

        elif choice == 4:
            search_patient()

        elif choice == 5:
            main_menu()

        elif choice == 6:
            assign_menu()

        elif choice == 7:
            doctors_menu()

        elif choice == 8:
            print("Thank you, Have a nice day")
            exit()

        else:
            print("invalid choice")


 # ----------------------------- code for assign doctors for patient-----------------------------

    def assign_doctors_patient():
        while True:
            pid=int(input("Enter patient_id: "))
            did=int(input("Enter doctor_id: "))
            date=input("Enter a date: ")
            insert="insert into patient_doctor (pid,did,Date) values(%s,%s,%s)"

            cur.execute(insert,(pid,did,date))
            conn.commit()
            display_doctor_patient()

            next_assign=input("DO you add another assign doctor to patient (yes/no): ")
            if next_assign == "no":
                break
            assign_menu()


 # ----------------------------  code for display assigned doctors  -----------------------------
    def display_doctor_patient():
        select=("select pd.id,p.pid,p.name,d.did, d.name,pd.Date from patient p join patient_doctor pd on p.pid = pd.pid join "
                "doctors d on pd.did = d.did")
        cur.execute(select)
        result = cur.fetchall()

        headers = ["Meeting_ID","pid", "patient Name","did","Doctor Name","DATE"]
        print(tabulate(result, headers=headers, tablefmt="heavy_grid"))

        assign_menu()

# --------------------- code for update doctor and patient -----------------------------
    def update_doctor_patient():
        pid=int(input("Enter patient id: "))
        did = int(input("Enter an did: "))
        date=input("Enter a date")
        id=int(input("Enter id for doctor patient updated meeting"))

        update_patient_doctor = "update patient_doctor SET pid=%s,did=%s,Date=%s where id=%s"
        cur.execute(update_patient_doctor, (pid,did,date,id))

        conn.commit()
        print("data updated")
        display_doctor_patient()

# --------------------------- code for search meeting -----------------------------
    def search_metting():
        pname=input("Enter a name of patient: ").capitalize().strip()

        search_dp=("select pd.id,p.pid,p.name,d.did, d.name,pd.Date from patient p join patient_doctor pd on p.pid = pd.pid "
                   "join doctors d on pd.did = d.did where p.name=%s")
        cur.execute(search_dp,pname)

        result=cur.fetchone()
        headers = ["Meeting_ID", "pid", "patient Name", "did", "Doctor Name","DATE"]

        if result is None:
            print("patient not available ")
        else:
            print(tabulate([result],headers=headers,tablefmt="heavy_grid"))

        assign_menu()

#  -------------------------- code for assign menu ------------------------------
    def assign_menu():
        print("Welcome in  assign menu")
        print("")
        print("1 for assign doctors for patient")
        print("2 for display assigned doctors for patient")
        print("3 for updated assigned docters for patient")
        print("4 for search meeting")
        print("5 go  main menu ")
        print("6 go  patient menu")
        print("7 go doctors menu ")
        print("8 for exit from project")
        print("")

        choice=int(input("Enter your choice: "))

        if choice == 1:
            assign_doctors_patient()

        elif choice == 2:
            display_doctor_patient()

        elif choice == 3:
            update_doctor_patient()

        elif choice == 4:
            search_metting()

        elif choice == 5:
            main_menu()

        elif choice == 6:
            patient_menu()

        elif choice == 7:
            doctors_menu()

        elif choice == 8:
            print("Thank you, Have a nice day")
            exit()

        else:
            print("Invalid choice")

    # ---------------------------- code for doctors ----------------------------
    def add_doctor():
        name=input("Enter doctor name= ")
        specialization=input("Enter specialization of doctor")
        insert="insert into doctors (name,specialization) values(%s,%s)"

        cur.execute(insert,(name,specialization))
        conn.commit()

        display_doctor()
        doctors_menu()

# ----------------------------- code for display doctors --------------------------------
    def display_doctor():
        cur.execute("select *from doctors")
        result=cur.fetchall()

        headers=["Doctor_id ","Doctor Name","Specialization"]
        print(tabulate(result,headers=headers,tablefmt="heavy_grid"))
        doctors_menu()

# --------------------------- code for delete doctor --------------------------------
    def delete_doctor():
        did = int(input("Enter id for delete patient= "))
        delete_data = "delete from doctors where did=%s"

        cur.execute(delete_data, did)
        print("data deleted")

        display_doctor()
        doctors_menu()

# -------------------------- code for doctor menu ----------------------------
    def doctors_menu():
        print("Doctors menu")
        print("1 for add doctor")
        print("2 for display doctors")
        print("3 for delete doctor")
        print("4 for main menu")
        print("5 for patient menu")
        print("6 fro assign menu")
        print("7 for exit from project")

        choice=int(input("Enter your choice: "))

        if choice ==1:
            add_doctor()

        elif choice == 2:
            display_doctor()

        elif choice == 3:
            delete_doctor()

        elif choice == 4:
            main_menu()

        elif choice == 5:
            patient_menu()

        elif choice == 6:
            assign_menu()

        elif choice == 7:
            print("Thank you, Have a nice day")
            exit()

        else:
            print("Invalid choice")


# ------------------------ code for main menu -----------------------------

    def main_menu():

        print("1 for patient menu")

        print("2 for assign menu")

        print("3 for doctors menu")

        print("4 for exit from project")

        print("")


        choice=int(input("Enter your choice: "))

        if choice == 1:
            patient_menu()

        elif choice == 2:
            assign_menu()

        elif choice == 3:
            doctors_menu()

        elif choice == 4:
            print("Thank you, Have a nice day")
            exit()

        else:
            print("Invalid choice")

    main_menu()

except Exception as err:
    print(err)

