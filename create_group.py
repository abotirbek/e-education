# from add_student import add_student
# from create_course import create_course
def create_group():
    groups = {
        "G1": {
            "name": "Python N10",
            "course": "C1",
            "students": ["S0000001"]
        }
    }
    num = 1
    while True:
        blank_gr = {}
        num += 1
        name = input('Yangi guruh nomi (0): ')
        if name == '0':
            break
        blank_gr['name']=name
        groups[f'G{num}']=blank_gr
    return groups
