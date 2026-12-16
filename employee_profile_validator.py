email = 'Fernanda.Andrade@company.com' # Declaring a variable with a string value, the employee's email address.
print(f'Email: {email}') # Utilizing the f-string function to format the string and include the email variable within it, making the code more readable and easy to understand.

at_position = email.find('@') # Utilizing the find() function to locate the position of the '@' character in the email variable and returning its index position.
print(f"Position of @: {at_position}") # Utilizing the find() function to locate the position of the '@' character in the email variable and returning its index position.

username = email[:at_position] # Utilizing slicing to extract the characters from the beginning of the email variable up to the position of the '@' character and assigning it to the username variable.
print(f'Username: {username}') # Utilizing the f-string function to format the string and include the username variable within it, making the code more readable and easy to understand.

has_at = '@' in email # Utilizing the 'in' operator to check if the '@' character is present in the email variable and returning a boolean value (True or False).
print(f'Has @ symbol: {has_at}') # Utilizing the f-string function to format the string and include the has_at variable within it, making the code more readable and easy to understand.
has_com = '.com' in email # Utilizing the 'in' operator to check if the '.com' substring is present in the email variable and returning a boolean value (True or False).
print(f'Has .com: {has_com}') # Utilizing the f-string function to format the string and include the has_com variable within it, making the code more readable and easy to understand.

messy_name = '  FeRnAnDa AnDrAdE  ' # Declaring a variable with a string value that contains leading and trailing whitespace characters.
print(f"Original name: '{messy_name}'") # Utilizing the f-string function to format the string and include the messy_name variable within it, making the code more readable and easy to understand.

clean_name =  messy_name.strip().title() # Utilizing the strip() function to remove leading and trailing whitespace characters from the messy_name variable, and then using the title() function to capitalize the first letter of each word in the cleaned string. The result is assigned to the clean_name variable.
print(f"Cleaned name: '{clean_name}'") # Utilizing the f-string function to format the string and include the clean_name variable within it, making the code more readable and easy to understand.

messy_email = '  FERNANDA.ANDRADE@COMPANY.COM  '
clean_email = messy_email.strip().lower() # Utilizing the strip() function to remove leading and trailing whitespace characters from the messy_email variable, and then using the lower() function to convert all characters in the cleaned string to lowercase. The result is assigned to the clean_email variable.
print(f"Cleaned email: '{clean_email}'") # Utilizing the f-string function to format the string and include the clean_email variable within it, making the code more readable and easy to understand.

name_badge = clean_name.upper() # Utilizing the upper() function to convert all characters in the clean_name variable to uppercase for the name badge. The result is assigned to the name_badge variable.
print(f'Name Badge: {name_badge}') # Utilizing the f-string function to format the string and include the name_badge variable within it, making the code more readable and easy to understand. The upper() function is used to convert all characters in the clean_name variable to uppercase for the name badge.

job_title = 'pSICOLOGA PARTICULAR'
clean_title = job_title.capitalize() # Utilizing the capitalize() function to convert the first character of the job_title variable to uppercase and the rest of the characters to lowercase. The result is assigned to the clean_title variable.
print(f'Job title: {clean_title}') # Utilizing the f-string function to format the string and include the clean_title variable within it, making the code more readable and easy to understand. The capitalize() function is used to convert the first character of the job_title variable to uppercase and the rest of the characters to lowercase.

at_pos = clean_email.find('@') # Utilizing the find() function to locate the position of the '@' character in the clean_email variable and returning its index position.
email_user = clean_email[:at_pos] # Utilizing slicing to extract the characters from the beginning of the clean_email variable up to the position of the '@' character and assigning it to the email_user variable.
print(f'Email: {clean_email}') # Utilizing the f-string function to format the string and include the clean_email variable within it, making the code more readable and easy to understand.
print(f'Email user: {email_user}') # Utilizing the f-string function to format the string and include the email_user variable within it, making the code more readable and easy to understand.

dipslay_name = email_user.replace('.',' ').title() # Utilizing the replace() function to replace the '.' character in the email_user variable with a space, and then using the title() function to capitalize the first letter of each word in the modified string. The result is assigned to the display_name variable.
print(f'Display name: {dipslay_name}') # Utilizing the f-string function to format the string and include the display_name variable within it, making the code more readable and easy to understand. The replace() function is used to replace the '.' character in the email_user variable with a space, and then using the title() function to capitalize the first letter of each word in the modified string.

phone = '123-456-7890' # Declaring a variable with a string value, the employee's phone number.
phone_clean = phone.replace('-','') # Utilizing the replace() function to remove the '-' character from the phone variable and assigning the result to the phone_clean variable. The replace() function is used to remove the '-' character from the phone variable.
print(f'Phone with dashes: {phone}') # Utilizing the f-string function to format the string and include the phone variable within it, making the code more readable and easy to understand.
print(f'Phone without dashes: {phone_clean}') # Utilizing the f-string function to format the string and include the phone_clean variable within it, making the code more readable and easy to understand.

full_address = '123 Main Street, Springfield, IL' # Declaring a variable with a string value, the employee's full address.
address_parts = full_address.split(', ') # Utilizing the split() function to split the full_address variable into a list of substrings based on the ', ' delimiter and assigning the result to the address_parts variable.
print(f'Address parts: {address_parts}') # Utilizing the f-string function to format the string and include the address_parts variable within it, making the code more readable and easy to understand. The split() function is used to split the full_address variable into a list of substrings based on the ', ' delimiter.

rejoined = ' | '.join(address_parts) # Utilizing the join() function to concatenate the elements of the address_parts list into a single string, with ' | ' as the separator between each element. The result is assigned to the rejoined variable.
print(f'Rejoined: {rejoined}') # Utilizing the f-string function to format the string and include the rejoined variable within it, making the code more readable and easy to understand. The join() function is used to concatenate the elements of the address_parts list into a single string, with ' | ' as the separator between each element.

employee_code = 'EMP-2024-SD' # Declaring a variable with a string value, the employee's code.
starts_with_emp = employee_code.startswith('EMP') # Utilizing the startswith() function to check if the employee_code variable starts with the substring 'EMP' and returning a boolean value (True or False).
ends_with_com = clean_email.endswith('.com') # Utilizing the endswith() function to check if the clean_email variable ends with the substring '.com' and returning a boolean value (True or False).

print(f'Code: {employee_code}') # Utilizing the f-string function to format the string and include the employee_code variable within it, making the code more readable and easy to understand.
print(f'Starts with EMP: {starts_with_emp}') # Utilizing the f-string function to format the string and include the starts_with_emp variable within it, making the code more readable and easy to understand.
print(f'Clean email: {clean_email}') # Utilizing the f-string function to format the string and include the clean_email variable within it, making the code more readable and easy to understand.
print(f'Ends with .com: {ends_with_com}') # Utilizing the f-string function to format the string and include the ends_with_com variable within it, making the code more readable and easy to understand.

badge_is_upper = name_badge.isupper() # Utilizing the isupper() function to check if all characters in the name_badge variable are uppercase and returning a boolean value (True or False).
print(f'Badge is uppercase: {badge_is_upper}') # Utilizing the f-string function to format the string and include the badge_is_upper variable within it, making the code more readable and easy to understand.

email_is_lower = clean_email.islower() # Utilizing the islower() function to check if all characters in the clean_email variable are lowercase and returning a boolean value (True or False).
print(f'Email is lowercase: {email_is_lower}') # Utilizing the f-string function to format the string and include the email_is_lower variable within it, making the code more readable and easy to understand.

dot_count = clean_email.count(('.')) # Utilizing the count() function to count the number of occurrences of the '.' character in the clean_email variable and returning the count as an integer value.
dash_count = employee_code.count(('-')) # Utilizing the count() function to count the number of occurrences of the '-' character in the employee_code variable and returning the count as an integer value.
print(f'Dots in email: {dot_count}') # Utilizing the f-string function to format the string and include the dot_count variable within it, making the code more readable and easy to understand.
print(f'Dashes in code: {dash_count}') # Utilizing the f-string function to format the string and include the dash_count variable within it, making the code more readable and easy to understand.