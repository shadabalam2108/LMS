
users = [
    {"username": "admin", "password": "admin123", "role": "admin"},
    {"username": "teacher", "password": "teach123", "role": "teacher"}
    ]

def teacher(func):
    def wrapper(cred):
        user=cred.get("username")
        pas=cred.get("password")
        for i in users:
            if i["username"]==user and i["password"]==pas  and i["role"]=="teacher":
                print(f"teacher {user} you are login successfully")
                return func(cred)
        print("invalid credential")
    return wrapper

def admin(func):
    def wrapper(cred):
        user=cred.get("username")
        pas=cred.get("password")
        for i in users:
            if i["username"]==user and i["password"]==pas  and i["role"]=="admin":
                print(f"admin {user} you are login successfully")
                return func(cred)
        print("invalid credential")
    return wrapper




class Student:
    id=0
  
    def __init__(self):
        self.stu_record=[]

    def average(self,marks):
        # self.marks=marks
        return sum(marks)/len(marks)
    
    def Grade(self,marks):
        if self.average(marks)>=90:
            self.grade="A"
        elif self.average(marks)>=75:
            self.grade="B"
        elif self.average(marks)>=50:
            self.grade="C"
        else:
            self.grade="D"
        return self.grade
    
    @admin
    def add_stu(self,name,age,email,marks):
        Student.id+=1
        self.name=name
        self.age=age
        self.email=email
        self.marks=marks

        self.stu_record.append({"id":Student.id,"name":self.name,"age":self.age,"email":self.email,"marks":self.marks,"average":self.average(self.marks),"grade":self.Grade(self.marks)})
        print("student record added successfully")

    @admin
    @teacher
    def view_all(self):

        print("id ","name ","age ","email ","grade")
        for stu in self.stu_record:

            print(stu["id"],stu["name"],stu["age"],stu["email"],stu["grade"])
    
    @admin
    @teacher
    def single_stu(self,id):
        if not self.stu_record:
            print("Record not found")
        else:
            print("student details")
            self.id=id
            for stu in self.stu_record:
                if self.id==stu["id"]:
                    for j in stu:
                        print(f"{j}:{stu[j]}")
    @admin
    @teacher
    def update_stu(self,id):
        for stu in self.stu_record:
            if stu["id"]==id:
                stu["name"]=self.name
                stu["age"]=self.age
                stu["email"]=self.email
                
    @admin
    def delet(self,id):
        print(self.stu_record)
        for stu in range(len(self.stu_record)):
            if self.stu_record[stu]["id"]==id:
                self.tem=stu
        del self.stu_record[self.tem]
        print(f"{stu['name']} has been deleted")

obj=Student()
obj.add_stu("Shadab",20,"shafa@gmail.com",[37,28,89])
obj.add_stu("Shan",26,"shadab@gmail.com",[90,88,89])
obj.single_stu(2)
# obj.delet(1)
# obj.single_stu(1)
# obj.view_all()











    
        