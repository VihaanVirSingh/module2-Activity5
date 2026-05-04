# parent class
class Person( object ):	
		
		def __init__(self, name, idnumber):
				self.name = name
				self.idnumber = idnumber
		def display(self):
				print(self.name)
				print(self.idnumber)

# child class
class Employee( Person ):		
		def __init__(self, name, idnumber, salary, post):
				self.salary = salary
				self.post = post

				Person.__init__(self, name, idnumber)

				

E1 = Employee('Alice', 20210401, 60000, "Intern")	
E2 = Employee('Bob', 20210402, 80000, "Manager")

print("Enter the name of the employee: ")
EN = input()
if EN == "Alice":
    E1.display()
elif EN == "Bob":
    E2.display()