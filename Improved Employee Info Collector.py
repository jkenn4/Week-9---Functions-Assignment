# Employee Info Collector - Improved Version
# This program collects information for up to 5 employees.
# It uses functions to gather and validate each piece of input,
# reducing repeated code and making the program more organized.

# Validation Functions

def validate_employee_id(emp_id):
    """Employee ID must be digits only and 7 characters or fewer."""
    return emp_id.isdigit() and len(emp_id) <= 7

def validate_employee_name(name):
    """Employee name cannot contain forbidden special characters."""
    forbidden_chars = set('!"@#$%^&*()_=+,<>/?;:[]{}\\')
    return not any(ch in forbidden_chars for ch in name)

def validate_employee_email(email):
    """Employee email cannot contain forbidden symbols."""
    forbidden_chars = set('!"\'#$%^&*()=+,<>/?;:[]{}\\')
    return not any(ch in forbidden_chars for ch in email)

def validate_employee_address(address):
    """Address is optional, but if provided, cannot contain forbidden symbols."""
    if address == "":
        return True
    forbidden_chars = set('!"\'@$%^&*_+=<>?;:[]{}')
    return not any(ch in forbidden_chars for ch in address)

# Input-Gathering Functions

def get_valid_input(prompt, validation_func, error_message):
    """
    Generic input function.
    Continues asking until validation_func returns True.
    """
    while True:
        value = input(prompt)
        if validation_func(value):
            return value
        print(error_message)

def collect_employee_info():
    """
    Gathers all required information for one employee.
    Returns an employee dictionary.
    """

    emp_id = get_valid_input(
        "Enter Employee ID (up to 7 digits): ",
        validate_employee_id,
        "Oops! That ID isn't valid. Try again.\n"
    )

    name = get_valid_input(
        "Enter Employee Name: ",
        validate_employee_name,
        "Hmm, that name has invalid characters. Try again.\n"
    )

    email = get_valid_input(
        "Enter Employee Email: ",
        validate_employee_email,
        "That email doesn't look right. Try again.\n"
    )

    address = get_valid_input(
        "Enter Employee Address (optional, press Enter to skip): ",
        validate_employee_address,
        "That address has invalid characters. Try again.\n"
    )

    # Build employee dictionary
    return {
        "employee_id": emp_id,
        "employee_name": name,
        "employee_email": email,
        "employee_address": address if address != "" else "No address provided"
    }

# Main Program Logic

employees = []
max_employees = 5

print("Welcome! Let's enter information for up to 5 employees.\n")

for i in range(max_employees):
    print(f"--- Employee {i + 1} ---")
    employee = collect_employee_info()   # ← cleaner, reusable function
    employees.append(employee)
    print("Employee added!\n")

# Display final results
print("\nHere are all the employee records:")
print(employees)