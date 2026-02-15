from random_id import create_student_id
def add_student():
    students = {
        "S0000001": {
            "name": "Ali",
            "group": "G1",
        }
    }
    while True:
        student_id = f'S{create_student_id()}'
        blank_st = {}
        name = input("Yangi o'quvchi ismi (0): ")
        if name == '0':
            break
        group = input("Qaysi guruhga qo'shiladi: ")
        blank_gr['students']=stduent_id
        blank_st['name']=name
        blank_st['group']=group
        students[student_id]=blank_st
    return students
print(add_student())