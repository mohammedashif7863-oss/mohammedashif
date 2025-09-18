class Donor():
    donor_count =0

    def __init__(self,name,blood_group,contact,email,age,gender):
        Donor.donor_count += 1
        self.user_id = f'DONOR{Donor.donor_count:04d}'
        self.name = name
        self.blood_group = blood_group
        self.contact = contact
        self.email = email
        self.age = age
        self.gender = gender

    def get_info(self):
        return {
            'UserID': self.user_id,
            'Name': self.name,
            'Blood Group': self.blood_group,
            'Contact': self.contact,
            'Email': self.email,
            'Age': self.age,
            'Gender': self.gender
        }