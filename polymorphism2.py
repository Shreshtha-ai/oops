class Teacher:
    def work(self):
        print("Teacher teaches students")

class Researcher:
    def work(self):
        print("Researcher conductus experiemnts")

class Administrator:
    def work(self):
        print("Administrator manages daily task")

staff = [Teacher(), Researcher(), Administrator()]

for person in staff:
    person.work()