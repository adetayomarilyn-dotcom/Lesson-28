class student:
    print("There are three students in this class")
    grade = 6
    
    def __init__(self, name, hobby):
        self.name = name
        self.hobby = hobby
Anjali = student("Anjali" , "coding")
Marilyn = student("Marilyn" , "reading")
Leah = student("Leah" , "painting")
print("Hi my name is " + Anjali.name + " and my hobby is " + Anjali.hobby)
print("Hi my name is {}".format(Anjali.name) + " and my hobby is {}".format(Anjali.hobby))