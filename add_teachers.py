from random_id import create_teacher_id
def add_teacher():
    teacher_ids = ['T0001']
    teachers = {
        "T0001": {
            "name": "Temur",
            "course": "C1",
        }
    }
    while True:
        blank = {}
        name = input("Yangi o'ustozning ismi (0): ")
        if name == '0':
            break
        course = input("Kurs nomi: ")
        blank['name']=name
        blank['group']=course
        teachers[f'T{create_teacher_id()}']=blank
        teacher_ids.append(f'T{create_teacher_id()}')
    return teachers