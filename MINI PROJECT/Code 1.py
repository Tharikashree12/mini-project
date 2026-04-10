class student:
    def __init__(self,name,reg_no,marks,branch):
        self.name = name
        self.reg_no = reg_no
        self.marks = marks
        self.branch = branch
    def display(self):
        print("Name:", self.name)
        print("Reg_no:", self.reg_no)
        print("Marks:", self.marks)
        print("Branch:", self.branch)
s1 = student(
    "Tharikashree",
    192319056,
    20,
    "BME"
)
s2 = student(
    "Priya",
    192319063,
    42,
    "CSE"
)
s3 = student(
    "Shree",
    192319062,
    22,
    "ECE"
)
s1.display()
s2.display()
s3.display()
