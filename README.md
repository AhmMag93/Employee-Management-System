# Employee-Management-System
Employee Management Systems - DEPI Assignement.
This program is created by Ahmed Maged as a project for Digital Egypt Pioneers Initiative (DEPI) launched by The Ministry of Communications and Information Technology (MCIT) - Egypt.

## Project Description
Python program that allows users to manage employee records using a single class (EmployeeManager). The program modifies a CSV file with the name "employees.csv." If there is no such file, the program creates one.

## Project Features
A menu based project with the following features:
1. Reading the employees' details from a CSV file        
2. Addin an employee
3. Updating an employee details
4. Deleting an employee
5. Searching for an employee
6. Listing the whole employees
7. Saving the employees' details into a CSV file

### Data collected and stored for the employees are:
1. ID
2. Name
3. Position
4. Salary
5. Email
    
## Data Validation
The programm validates the data according to the following criteria.
- __ID:__
    - Five numerical digits only
- __Name:__
    - Accepts letters, spaces and commas
    - Length should be 3 - 50 characters
- __Posistion:__
    - Accepts letters, numbers, spaces and commas
    - Length should be 3 - 50 characters
- __Salary:__
    - Accepts numerical digits only
    - Salary should be more than 6000
- __Email:__
    - Email can only contain:
        - Alphabetical charachters
        - Numbers
        - Special characters: ! # $ % & ' * + - / = ? ^ _ { } | ~ `
        - Dots "." as long as they are not at the start or end of the name and are not consecutive
    - Maximum length of local name (before "@") is 64 characters
    - Maximum length of domain name (after "@") is 255 characters

## Employees.csv
The program reads and loads "employees.csv" into the employees dictionary when prompted to start the program. If the the file is not in the same folder, it will create it.

## Saving
The program will not auto save to "employees.csv" unless it is prompted to do so. This is to prevent uninteded changes to the CSV file. <ins>__It is advisable to command the program to save frequently when using the program.__</ins>

## Required Libraries
Prior to using the program, the following libraries are required for the program to work correctly. Please ensure to install them.
- Sys
- re
- tabulate
- csv
- copy
- pyfiglet

## Developer Information And Contact
__Name:__ Ahmed Maged Abdelkhalek

__Email:__ [ahmmag93@gmail.com](mailto:ahmmag93@gmail.com)

__linkedIn:__ [linkedin.com/in/ahmmag93](https://linkedin.com/in/ahmmag93)

__GitHub:__ [github.com/ahmmag93](https://github.com/ahmmag93)
