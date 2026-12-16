first_name = 'Fernanda' # Declaring a variable with a string value, the employee's first name.
last_name = 'Andrade' # Declaring a variable with a string value, the employee's last name.


full_name = first_name + ' ' + last_name # Concatenating variables by adding a space between them and assigning the result to the variable full_name.


address = '123 Main Street' # Declaring a variable with a string value, the employee's address.
address += ', Apartment 4B' # If there is any missing information in the string variable, we can add a new string to the end of the already stored string in the variable using += followed by the new string to add/complement.

employee_age = 25 # Declaring a variable with an integer value, the employee's age.
employee_info = full_name + ' is ' + str(employee_age) + ' years old.' # Declaring a variable with a string value by concatenating with the + operator using the full_name variable with a space and adding the employee_age variable converted to a string with the str() function.

print(employee_info)

experience_years = 5
experience_info = 'Expecience: ' + str(experience_years) + ' years.'
print(experience_info)

position = 'Psychologist'
salary = 75000

employee_card = f'Employee: {full_name} | Age: {employee_age} | Position: {position} | Salary: $ {salary}' # Utilizing the f-string function to format the string and include variables within it, making the code more readable and easy to understand.
print(employee_card)

employee_code = 'PSI-2027-FA-001'
department = employee_code[0:3] # Utilizing slicing to extract the first 3 characters from the employee_code variable and assigning it to the department variable.
print(department)

year_code = employee_code[4:8]
initials = employee_code[9:11]
print(year_code)
print(initials)

last_three = employee_code[-3:]
print(last_three)