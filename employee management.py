import sys
import re
from tabulate import tabulate
import csv
import itertools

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




emps = EmployeeManager()
emps.add_employee()
emps.employees = {"10001": {"name": "Ahmed", "position": "AAA", "salary": 6000, "email": "aaa@qnb.com"},
             "10010": {"name": "Maged", "position": "BBB", "salary": 7000, "email": "bbb@qnb.com"},
             "10003": {"name": "Ahmed", "position": "CCC", "salary": 38000, "email": "ccc@qnb.com"},
             "10004": {"name": "Abdelkhalek", "position": "DDD", "salary": 9000, "email": "ddd@qnb.com"},
             "10005": {"name": "Mohamed", "position": "EEE", "salary": 5000, "email": "eee@qnb.com"},
             "10006": {"name": "Shabaan", "position": "FFF", "salary": 6000, "email": "fff@qnb.com"}}

emps.view_employees()
emps.write_csv()