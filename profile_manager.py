import json
import re

print("_____PROFILE MANAGER_____")
# NAME VALIDATION
while True:
    name = input("Enter your name: ")
    if len(name.strip()) >= 2:
        break
    print("Name must be at least 2 characters.")

# AGE VALIDATION
while True:
    age = input("Enter your age: ")
    if age.isdigit() and 0 < int(age) < 130:
        age = int(age)
        break
    print("Age must be a number between 1 and 129.")

# EMAIL VALIDATION
while True:
    email = input("Enter your email: ")
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if re.match(pattern, email):
        break
    print("Enter a valid email address.")

# PHONE NUMBER VALIDATION
while True:
    phone_number = input("Enter your Phone number: ")
    if phone_number.isdigit() and len(phone_number) >= 11:
        break
    print("Enter a valid Phone number.")

while True:
    address = input("Enter your address: ").strip()
    if len(address) >= 5:
        break
    print("Address must be at least 5 characters.")


print("USER DETAILS:")
print("Name:", name)
print("Age:", age)
print("Email:", email)
print("Phone number:", phone_number)
print("Address:", address)


profile = {
    "Name": name,
    "Age": age,
    "Email": email,
    "Phone_number": phone_number,
    "Address": address
}
with open("profile.json", "w") as file:
    json.dump(profile, file, indent=4)

print("\nProfile saved successfully!")