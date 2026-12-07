# Day-2 -----constructor in Python 


# -> scripting language - php, preal
# -> procedural language - use functions --ex-c
# -> object oriented language - uses class,and object ---ex = python , java


class Mentor:
    def __init__(self, name, age, skills):
        self.name = name
        self.age = age
        self.skills = skills

    def teach(self):
        print(f"{self.name} is teaching {self.skills}")


m1 = Mentor("Ayush", 25, "Java")

print(m1.name, m1.age, m1.skills)
m1.teach()

m2 = Mentor("Gamana", 24, "Python")

print(m2.name, m2.age, m2.skills)
m2.teach()

















