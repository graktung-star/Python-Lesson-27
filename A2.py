class Employee:
    def __init__(self):
        print('Employeee created')

    def __del__(self):
        print("DESTRUCTION AWAITS!!!")

def Create_obj():
    print('REPAIRING THE CHAOS COMES AT A PRICE!')
    obj = Employee()
    print('FUNCTION ENDED!')
    return obj
print('Calling Create_obj() function....')
obj = Create_obj()
print('PROGRAM ENDED!!')
del obj