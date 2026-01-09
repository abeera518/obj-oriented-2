class Employee:
    def __init__(self):
        print("Employee constructor called")


    def __del__(self):
        print("Employee destructor called")

obj = Employee()
del obj