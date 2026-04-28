
# We have faker package to generate random data.
# We can use it to generate random names, addresses, phone numbers, etc.

from faker import Faker
import random
import string

class RandomData:
    def __init__(self):
        self.fake = Faker()

    def get_first_name(self):
        return self.fake.first_name()
    def get_last_name(self):
        return self.fake.last_name()
    def get_full_name(self):
        return self.fake.full_name()
    def get_email(self):
        return self.fake.email()
    def get_phone_number(self):
        return self.fake.phone_number()
    def get_address(self):
        return self.fake.address()
    def get_random_string(self, length=10):
        letters = string.ascii_letters
        return ''.join(random.choice(letters) for i in range(length))

