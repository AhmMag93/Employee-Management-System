import sys
import re
from tabulate import tabulate
import csv

def main ():
    emps = EmployeeManager()
    emps.read_csv()
    main_menu()

    




class EmployeeManager:
    employees = {}

    def add_employee (self, EID = None, name = None, position = None, salary= None, email= None):
        EID = get_ID (ID = EID, employees = self.employees)
        name = get_name (name)
        position = get_position (position)
        salary = get_salary (salary)
        email  = get_email (email)
        self.employees [EID] = {"name": name, "position": position, "salary": salary, "email": email}

    def view_employees (self):
            headers = ["ID", "Name", "Position", "Salary", "E-mail"]
            print (tabulate([[k,] + list(self.employees[k].values()) for k in sorted(self.employees.keys())], headers = headers, tablefmt="grid"))

    def write_csv (self):
        with open ("employees.csv", "w", newline= "") as csvfile:
            field_names = ["ID", "name", "position", "salary", "email"]
            writer = csv.DictWriter(csvfile, fieldnames=field_names)

            writer.writeheader()
            for ID in sorted(self.employees):
                writer.writerow({field: self.employees[ID].get(field) or ID for field in field_names})

    def read_csv (self):
        with open ("employees.csv", "r", newline= "") as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:
                self.employees [row["ID"]] = {'name': row["name"], "position": row["position"], "salary": int(row["salary"]), "email": row["email"]}
    
    def check (self, sID = None):
        if sID == None:
            sID = input ("Please enter employee ID: ")
        while True:
            if sID in list(self.employees.keys()):
                return sID
            else:
                sID = input ("Please enter a valid ID: ")
    
    def search(self, sID = None):
            sID = self.check (sID)
            headers = ["ID", "Name", "Position", "Salary", "E-mail"]
            print(tabulate([[sID,] + list(self.employees[sID].values())], headers = headers, tablefmt="grid"))



def get_ID (employees: dict, ID: str = None):
    while True:
        ID = check_ID(ID)
        try:
            if ID in employees.keys():
                print ("ID already exsists! ", end = "")
                raise ValueError ("ID Already Exsists. ")
            else:
                return ID
        except:
            ID = input ("Please Enter a Valid ID: ")

def check_ID (ID: str = None): ####
    # Checks whether the ID is correct (i.e 5-digit number and asks to enter it correctly):
    while True:
        try:
            if ID == None:
                ID = input ("Please Enter 5-digit Employee ID: ").strip()
            pattern = r"(?P<m>^\d{5}$)"
            string = ID
            if m := re.match(pattern, string):
                return ID
            else:
                print ("ID Should only be 5 digits [0-9]. ", end = "")
                raise NameError("ID Should only be 5 digits ")
        except:
            ID = input ("Please Enter a Valid 5-digit ID: ").strip()

def get_name (name: str = None):####
    while True:
        try:
            if name == None:
                name = input ("Please Enter Employee Name: ")
            pattern = r"(?P<n>^[a-zA-Z- ]{3,50}$)"
            string = name.strip().title()
            if re.match(pattern, string):
                return string
            else:
                print ("""Name Should only be 3-50 digits. Allowed Characters Are Letters, Dashes'-', And Spaces.
                       length Between 3 and 50 characters""", end = "")
                raise NameError("Invalid Name")
        except NameError:
            name = input ("Please Enter a Valid Name: ")

def get_position (position: str = None):####
    while True:
        try:
            if position == None:
                position = input ("Please Enter Employee Position: ")
            pattern = r"(?P<n>^[a-zA-Z0-9 ]{3,50}$)"
            string = position.strip().title()
            if re.match(pattern, string):
                return string
            else:
                print ("""Position Should only be 3-50 digits. Allowed Characters Are Letters, Dashes'-', And Spaces.
                       length Between 3 and 50 characters""", end = "")
                raise NameError("Invalid Position")
        except NameError:
            position = input ("Please Enter a Valid Position: ")

def get_salary (salary: int = None):####
    while True:
        try:
            if salary == None:
                salary = int(input ("Please Enter Employee Salary: "))
            if salary >= 6000:
                return salary
            else:
                raise ValueError("Invalid Position")
        except ValueError:
            print ("""Salary Should Be More Than 6000 EGP. """, end = "")
            salary = int(input ("Please Enter a Valid Salary: "))

def get_email (email: str = None):####

    while True:
        try:
            if email == None:
                email = input ("Please Enter Employee Email: ")
            pattern = r"^(?P<local>(?P<local1>[a-zA-Z0-9\!\#\$\%\&\'\*\+\-\/\=\?\^\_\{\}\|\~\`]+)(?P<local2>\.[a-zA-Z0-9\!\#\$\%\&\'\*\+\-\/\=\?\^\_\{\}\|\~\`]+)*)@{1}(?P<dom>(?P<dom1>[a-zA-Z0-9\!\#\$\%\&\'\*\+\-\/\=\?\^\_\{\}\|\~\`]+)(?P<dom2>\.[a-zA-Z0-9\!\#\$\%\&\'\*\+\-\/\=\?\^\_\{\}\|\~\`]+)+)$"
            string = email.strip().lower()
            if remail:= re.fullmatch(pattern, string) == None:
                if len (remail["local"]) > 64:
                    if len (remail["dom"]) > 255:
                        raise NameError ("Invaild Email")
            return string          
        except:
            print ("""Invalid Email Address. Email Address Can Only Contain The Following:
            - Alphabetical Charachters 
            - Numbers
            - Special Characters: ! # $ % & ' * + - / = ? ^ _ { } | ~ `
            - Dots "." As Long As They Are Not Consecutive, At The Start Or At The End Of The Name
            - Maximum Length Of Local Name (before "@") is 64 Characters
            - Maximum Length Of Domain Name (after "@") is 255 Characters 
            """, end = "")
            email = input ("Please Enter a Valid email: ")

def save():
    emps.write_csv()

def exit ():
    x = input ("Would you like to save (Yes / No)? ").strip().casefold()
    while True:
        match x:
            case "yes":
                save()
                break
            case "no":
                break
            case _:
                input ("Please enter a valid response. Would you like to save (Yes / No)? ").strip().casefold()
    sys.exit


def main_menu ():
    while True:
        try:
            print ("""
Employee Manager System:
                   1- "Add" an employee (A)
                   2- "Update" an employee (U)
                   3- "Delete" an employee (D)
                   4- "Search" for an employee (S)
                   5- "List" the whole employees (L)
                   6- "Save" (SA)
                   7- "Exit" (E)
To responde, please type either the number, the quoted word or letter(s).
                   """)
            x = input ("What would you like to do? ").strip().casefold()
        while True:
            match x:
                case "add"|"a"| 1:
                    emps.add_employee()
                    break
                case "update"|"u"| 2:


                case "delete"|"d"| 3:


                case "search"|"s" | 4:
                    emps.search()
                    break
                case "list"|"l" | 5:
                    emps.view_employees()
                    break
                case "save"|"sa" | 6:
                    save()
                case "exit"|"e" | 7:
                    exit () 
                case _:
                       x = input ("please enter a valid response: ")


emps = EmployeeManager()
emps.read_csv()
emps.view_employees()