# date- 1 dec 2026----introduction to oops

# oops-   Object-Oriented Programming System
# object orientation
# object--entity that exist in real world
# orientation -- way of approach
# -- It is a programming approach based on classes and objects.
# -- It helps us write code that is reusable, modular, secure, and easy to maintain.


# 1. class = A class is a blueprint or template for creating objects.
# 2. object = An instance of a class.

# Example 1
class student:
    name = "kamlesh"
    cgpa = 7.13
    age = 22
    def study(self):
        print("kamlesh studies")
    def project(self):
        print("kamlesh does project")
s = student()
print(s.name,s.cgpa,s.age)
s.study()
s.project()

# example 2
class Mentor:
    name = "gamana"
    age = 30
    skill = "Python"
    def teach(self):
        print("gamana teches python")
    def grooms(self):
        print("gamana grooms students")
    def project(self):
        print("gamana guidesin the project")
m = Mentor()
print(m.name,m.age,m.skill)
m.teach()
m.project()
m.grooms()


# 3. inheritence = One class acquires properties and methods of another class.
# 4. polymorphism = One method or interface can behave differently in different situations.
# 5. encapsulation = Wrapping data and methods into a single unit and controlling access to data.
# 6. abstraction = Hiding implementation details and showing only essential features.

