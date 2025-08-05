import sys
import re
from tabulate import tabulate
import csv
import copy
from pyfiglet import Figlet


def main():
    """
    Main Function.

    Side Effects:
    intiate global object emps. \n
    """

    global emps
    emps = EmployeeManager()
    emps.read_csv()
    f = Figlet(font="slant")
    print(f.renderText("EMPLOYEE MANAGER SYSTEM"))
    main_menu()


class EmployeeManager:
    """
    The main class of the project. Creats a dictionary of employees.
    """

    employees = {}

    def add_employee(
        self,
        EID: str = None,
        name: str = None,
        position: str = None,
        salary: int = None,
        email: str = None,
    ):
        """
        Adds an employee with complete details.

        :param EID: Employee ID.
        :type EID: str
        :param name: Employee name.
        :type name: str
        :param position: Employee position.
        :type position: str
        :param salary: Employee salary.
        :type salary: int
        :param email: Employee email.
        :type email: str

        :return: None

        Side Effects:
        -------
            Adds employee to employee dictionary \n
            prints feedback
        """
        EID = get_ID(ID=EID, employees=self.employees)
        name = get_name(name)
        position = get_position(position)
        salary = get_salary(salary)
        email = get_email(email)
        self.employees[EID] = {
            "name": name,
            "position": position,
            "salary": salary,
            "email": email,
        }
        print(
            f"{name}, ID: {EID} is added as a(n) {position} at the salary of {salary}. "
        )

    def view_employees(self):
        """
        Prints a table of the current employees.

        :return: None

        Side Effects:
        -------------
        Prints table of the current employees
        """
        headers = ["ID", "Name", "Position", "Salary", "E-mail"]
        print(
            tabulate(
                [
                    [
                        k,
                    ]
                    + list(self.employees[k].values())
                    for k in sorted(self.employees.keys())
                ],
                headers=headers,
                tablefmt="grid",
            )
        )

    def write_csv(self):
        """
        Writes CSV with the current emplyees.

        :return: None

        Side Effects:
        ------------
        Creates / overwrites a CSV file 'employees.csv' that includes employees details.
        """
        with open("employees.csv", "w", newline="") as csvfile:
            field_names = ["ID", "name", "position", "salary", "email"]
            writer = csv.DictWriter(csvfile, fieldnames=field_names)

            writer.writeheader()
            for ID in sorted(self.employees):
                writer.writerow(
                    {
                        field: self.employees[ID].get(field) or ID
                        for field in field_names
                    }
                )

    def read_csv(self):
        """
        Reads and loads CSV into Dict.

        :return: None

        Side Effects:
        -------------
        Loads employees from CSV to employee dictionary
        """
        with open("employees.csv", "r", newline="") as csvfile:
            reader = csv.DictReader(csvfile)

            for row in reader:
                self.employees[row["ID"]] = {
                    "name": row["name"],
                    "position": row["position"],
                    "salary": int(row["salary"]),
                    "email": row["email"],
                }

    def check(self, sID: str = None):
        """
        checks that employee ID is already in use. \n
        Asks for a valid ID if there is no employee with this ID.

        :param sID: Employee ID.
        :type sID: str

        :return: Checked ID \n
        :rtype: str
        """
        if sID == None:
            sID = input("Please enter employee ID: ")
        while True:
            if sID in list(self.employees.keys()):
                return sID
            else:
                sID = input("Employee not found. Please enter a valid ID: ")

    def search(self, sID=None):
        """
        Searchs and prints employee details using employee ID. \n
        Asks for a valid ID if there is no employee with this ID.

        :param sID: Employee ID.
        :type sID: str

        :return: Checked ID \n
        :rtype: str \n

        Side Effects:
        -------------
        Prints emplyee details
        """
        sID = self.check(sID)
        headers = ["ID", "Name", "Position", "Salary", "E-mail"]
        print(
            tabulate(
                [
                    [
                        sID,
                    ]
                    + list(self.employees[sID].values())
                ],
                headers=headers,
                tablefmt="grid",
            )
        )
        return sID

    def delete(self, sID=None):
        """
        Searchs and deletes employee using employee ID. \n
        Asks for a valid ID if there is no employee with this ID.

        :param sID: Employee ID.
        :type EID: str

        :return: None \n

        Side Effects:
        -------------
        Prints employee details \n
        Deletes employee from the employee dict\n
        Asks for confirmation to delete \n
        Prints feedback
        """
        sID = self.search(sID)
        while True:
            x = (
                input("Are you sure to delete this employee (Yes / No)? ")
                .casefold()
                .strip()
            )
            n = self.employees[sID]["name"]
            if x == "yes":
                del self.employees[sID]
                print(f"Employee {n} with ID {sID} is deleted.")
                break
            elif x == "no":
                print(f"Employee {n} with ID {sID} is NOT deleted.")
                break
            else:
                print("Invalid input. Please enter a valid answer. ", end="")

    def save(self):
        """
        Saves CSV file and prints feedback.

        :return: None \n

        Side Effects:
        -------------
        Saves CSV file with the name "employees.csv" \n
        Prints feedback
        """
        self.write_csv()
        print("File Saved.")

    def update(self, sID=None):
        """
        Searchs and updates employee details using employee ID. \n
        Asks for a valid ID if there is no employee with this ID.

        :param sID: Employee ID.
        :type EID: str

        :return: None \n

        Side Effects:
        -------------
        Update employee dictionary through a series of questions and inputs \n
        Prints feedback
        """
        sID = self.search(sID)
        for key in list(self.employees[sID].keys()):
            while True:
                x = (
                    input(
                        f"Do you want to update {self.employees[sID]["name"]}'s {key} (Yes / No)? "
                    )
                    .casefold()
                    .strip()
                )
                n = self.employees[sID]["name"]
                iterable_before = copy.copy(self.employees[sID][key])
                if x == "yes":
                    match key:
                        case "name":
                            self.employees[sID][key] = get_name()
                            print(
                                f"{n}'s {key} is changed from {iterable_before} to {self.employees[sID][key]}."
                            )

                        case "position":
                            self.employees[sID][key] = get_position()
                            print(
                                f"{n}'s {key} is changed from {iterable_before} to {self.employees[sID][key]}."
                            )

                        case "salary":
                            self.employees[sID][key] = get_salary()
                            print(
                                f"{n}'s {key} is changed from {iterable_before} to {self.employees[sID][key]}."
                            )

                        case "email":
                            self.employees[sID][key] = get_email()
                            print(
                                f"{n}'s {key} is changed from {iterable_before} to {self.employees[sID][key]}."
                            )
                    break
                elif x == "no":
                    print(f"{n}'s {key} is not changed.")
                    break
                else:
                    print("Invalid input. Please enter a valid answer. ", end="")


def get_ID(employees: dict, ID: str = None):
    """
    Checks whether the ID is in the keys of employees dictionary. \n
    If ID is not entered, it will ask to input ID \n
    If the ID is there or invalid it will ask for another ID. \n
    If the ID is not in employee dictionary, and vaild, it will return it.

    :param ID: Employee ID.
    :type ID: str
    :param employees: Employees dictionary
    :type employees: dict

    :return: ID of the employee
    :rtype: str
    """
    while True:
        ID = check_ID(ID)
        try:
            if ID in employees.keys():
                print("ID already exsists! ", end="")
                raise ValueError("ID Already Exsists. ")
            else:
                return ID
        except:
            ID = input("Please Enter a Valid ID: ")


def check_ID(ID: str = None):
    """
    Checks whether the ID is a 5 numrical digits.\n
    If ID is not entered, it will ask to input ID \n
    Asks for another entry if it is not valid.

    :param ID: Employee ID.
    :type ID: str

    :return: ID of the employee
    :rtype: str
    """
    while True:
        try:
            if ID == None:
                ID = input("Please Enter 5-digit Employee ID: ").strip()
            pattern = r"(?P<m>^\d{5}$)"
            string = ID
            if m := re.match(pattern, string):
                return ID
            else:
                print("ID Should only be 5 digits [0-9]. ", end="")
                raise NameError("ID Should only be 5 digits ")
        except:
            ID = input("Please Enter a Valid 5-digit ID: ").strip()


def get_name(name: str = None):
    """
    Checks whether the name is consisted of valid alphabetical digits.\n
    If name is not entered, it will ask to input name. \n
    Asks for another entry if it is not valid.

    :param name: Employee name.
    :type name: str

    :return: Name of the employee
    :rtype: str
    """
    while True:
        try:
            if name == None:
                name = input("Please Enter Employee Name: ")
            pattern = r"(?P<n>^[a-zA-Z- ]{3,50}$)"
            string = name.strip().title()
            if re.match(pattern, string):
                return string
            else:
                print(
                    """Name Should only be 3-50 digits. Allowed Characters Are Letters, Dashes'-', And Spaces.
                       length Between 3 and 50 characters""",
                    end="",
                )
                raise NameError("Invalid Name")
        except NameError:
            name = input("Please Enter a Valid Name: ")


def get_position(position: str = None):
    """
    Checks whether the position is consisted of valid alphabetical digits.\n
    If position is not entered, it will ask to input position. \n
    Asks for another entry if it is not valid.

    :param position: Employee position.
    :type position: str

    :return: Position of the employee
    :rtype: str
    """
    while True:
        try:
            if position == None:
                position = input("Please Enter Employee Position: ")
            pattern = r"(?P<n>^[a-zA-Z0-9 \,]{3,50}$)"
            string = position.strip().title()
            if re.match(pattern, string):
                return string
            else:
                print(
                    """Position Should only be 3-50 digits. Allowed Characters Are Letters, Dashes'-', And Spaces.
                       length Between 3 and 50 characters""",
                    end="",
                )
                raise NameError("Invalid Position")
        except NameError:
            position = input("Please Enter a Valid Position: ")


def get_salary(salary: int = None):
    """
    Checks whether the salary is valid (>= 6000).\n
    If salary is not entered, it will ask to input salary. \n
    Asks for another entry if it is not valid.

    :param salary: Employee salary.
    :type position: int

    :return: Salary of the employee
    :rtype: int
    """
    while True:
        try:
            if salary == None:
                salary = int(input("Please Enter Employee Salary: "))
            if salary >= 6000:
                return salary
            else:
                raise ValueError("Invalid Position")
        except ValueError:
            print("""Salary Should Be More Than 6000 EGP. """, end="")
            salary = int(input("Please Enter a Valid Salary: "))


def get_email(email: str = None):
    """
    Checks whether the email is consisted of valid digits.\n
    If email is not entered, it will ask to input email. \n
    Asks for another entry if it is not valid.

    :param position: Employee email.
    :type position: str

    :return: Email of the employee
    :rtype: str
    """
    while True:
        try:
            if email == None:
                email = input("Please Enter Employee Email: ")
            pattern = r"^(?P<local>(?P<local1>[a-zA-Z0-9\!\#\$\%\&\'\*\+\-\/\=\?\^\_\{\}\|\~\`]+)(?P<local2>\.[a-zA-Z0-9\!\#\$\%\&\'\*\+\-\/\=\?\^\_\{\}\|\~\`]+)*)@{1}(?P<dom>(?P<dom1>[a-zA-Z0-9\!\#\$\%\&\'\*\+\-\/\=\?\^\_\{\}\|\~\`]+)(?P<dom2>\.[a-zA-Z0-9\!\#\$\%\&\'\*\+\-\/\=\?\^\_\{\}\|\~\`]+)+)$"
            string = email.strip().lower()
            if remail := re.fullmatch(pattern, string) == None:
                if len(remail["local"]) > 64:
                    if len(remail["dom"]) > 255:
                        raise NameError("Invaild Email")
            return string
        except:
            print(
                """Invalid Email Address. Email Address Can Only Contain The Following:
            - Alphabetical Charachters 
            - Numbers
            - Special Characters: ! # $ % & ' * + - / = ? ^ _ { } | ~ `
            - Dots "." As Long As They Are Not Consecutive, At The Start Or At The End Of The Name
            - Maximum Length Of Local Name (before "@") is 64 Characters
            - Maximum Length Of Domain Name (after "@") is 255 Characters 
            """,
                end="",
            )
            email = input("Please Enter a Valid email: ")


def exit():
    """
    Used to exit from the program.\n
    Has the ability to save 'employees.csv' file. \n

    :return: None

    Side Effects
    -------------
    Can save 'employees.csv' file
    """
    x = input("Would you like to save (Yes / No)? ").strip().casefold()
    while True:
        match x:
            case "yes":
                emps.save()
                break
            case "no":
                break
            case _:
                input(
                    "Please enter a valid response. Would you like to save (Yes / No)? "
                ).strip().casefold()
    sys.exit()


def main_menu():
    """
    Main menu of the program that is used to navigate through the program.

    :return: None

    Side Effects
    ------------
    Used to navigate and run all the other functions
    """
    while True:
        print(
            """
Employee Manager System:
                1- "Add" an employee (A)
                2- "Update" an employee (U)
                3- "Delete" an employee (D)
                4- "Search" for an employee (S)
                5- "List" the whole employees (L)
                6- "Save" (SA)
                7- "Exit" (E)
To respond, please type either the number, the quoted word or letter(s).
                """
        )
        x = input("What would you like to do? ").strip().casefold()
        while True:
            match x:
                case "add" | "a" | "1":
                    emps.add_employee()
                    break
                case "update" | "u" | "2":
                    emps.update()
                    break
                case "delete" | "d" | "3":
                    emps.delete()
                    break
                case "search" | "s" | "4":
                    emps.search()
                    break
                case "list" | "l" | "5":
                    emps.view_employees()
                    break
                case "save" | "sa" | "6":
                    emps.save()
                    break
                case "exit" | "e" | "7":
                    exit()
                case _:
                    x = input("please enter a valid response: ")


if __name__ == "__main__":
    main()
