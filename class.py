class student:
    name="mansi"
    grade=12
    def introduction(self):
        print("hello")
    def details(self):
        print("my name is:",self.name)
        print("i am in grade:",self.grade)
obj=student()
obj.introduction()
obj.details()        