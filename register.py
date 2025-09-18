from donor import Donor
from database import donor_records
def register_donor():
    print("Enter Donor Details")
    name = input("Name: ")
    blood_group = input("Blood Group: ")
    contact = input("Contact: ")
    email = input("Email: ")
    age = int(input("Age: "))
    gender = input("Gender: ")
    new_donor = Donor(name, blood_group, contact, email, age, gender)
    donor_records.append(new_donor)
    print(f"\nDonor Registered Successfully. User ID: {new_donor.user_id}\n")