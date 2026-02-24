class Student:
    college_name="ABC college" 
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        print("adding new student in database")
s1=Student("peal",98)
print(s1.name,s1.marks)
s2=Student("Krish",87)
print(s2.name,s2.marks)
print(s2.college_name)