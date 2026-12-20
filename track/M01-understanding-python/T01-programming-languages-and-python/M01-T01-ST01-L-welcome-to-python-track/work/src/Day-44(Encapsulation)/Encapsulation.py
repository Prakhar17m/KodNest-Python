# encapsulation - 
# - wrapping data and data memebers into a singke unit cand can't access dirctly
# - this provide data security
# - we can access elements using the access  modifiers
#    -- private: __balance
#               these can be acces using getter, setter and name mangling
#    -- protected: _balanace
#               these can be access be the class and the sub class, _balane
#    -- public: balance
   
## private access modifier 
class Bank:
    def __init__(self):
        self.__balance = 0  # private attribute

    def get_balance(self):
        return self.__balance

    def set_balance(self, balance):
        if balance >= 0:
            self.__balance = balance
        else:
            print("Invalid balance. Please enter a positive value.")
B = Bank()
print(B.get_balance())
   
   
# name mangling - 
#   - due to this name manging encapsulate is waste in python  
#   - It is a mechanism in Python that changes the name of a class variable or method that starts with two leading underscores (__).
print(B._bank__balance) # accessing private attributes    
   
   
   
   
   
## protected access midifier
class Employee:
    def __init__(self):
        self._salary = 10000

    def display(self):
        print(self._salary)

class Developer(Employee):
    def display(self):
        print(f"Developer salary: {self._salary}")

e = Employee()
e.display()
d = Developer()
d.display()

## Public - balance , Anywhere
class Student:
    def __init__(self):
        self.name = "Gamana"
        self.password = 123

s = Student()
print(s.name)
print(s.password)
   
   
   
   
   
   
   
   
   
   
# Practice 1- build candidate profile with differtent access levels

class CandidateProfile:
    def __init__(self, name, email, score):
        # Create a public name attribute
        self.name = name
        # Create a protected email attribute
        self._email = email
        # Create a private score attribute
        self.__score = score

    def get_email(self):
        # Return the protected email
        return f"Email: {self._email}"

    def get_score(self):
        # Return the private score
        return f"Score: {self.__score}"


name = input().strip()
email = input().strip()
score = int(input())
# Create one CandidateProfile object
candidate = CandidateProfile(name, email, score)
print("CANDIDATE PROFILE")
# Print the name directly
print("Name:", candidate.name)
# Print the email using get_email()
print(candidate.get_email())
# Print the score using get_score()
print(candidate.get_score())





# practice 2 - protect and update a private student score

class StudentProfile:
    def __init__(self, name, score):
        self.name = name
        # Store the score in a private attribute
        self.__score = score
    def get_score(self):
        # Return the private score
        return self.__score
    def set_score(self, new_score):
        # Update and return True when the score is valid
        if 0 <= new_score <= 100:
            self.__score = new_score
            return True
        # Return False without updating when it is invalid
        else:
            return False
name = input().strip()
initial_score = int(input())
new_score = int(input())
# Create one StudentProfile object
student = StudentProfile(name, initial_score)
# Call set_score() and store its Boolean result
b = student.set_score(new_score)
# Display the update result
if b:
    print("Score Updated")
    print(f"Name: {student.name}")
    print(f"Final Score: {student.get_score()}")
else:
    print("Invalid Score")
    print(f"Name: {student.name}")
    print(f"Final Score: {student.get_score()}")





# practice 3 - 

class BankAccount:
    def __init__(self):
        self.__balance = 0

    def deposit(self, amount):
        self.__balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def get_balance(self):
        print("Current Balance:", self.__balance)

account = BankAccount()

account.deposit(5000)
account.withdraw(2000)
account.get_balance()
































