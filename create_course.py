# from main import main
def create_course():
    num = 1
    courses = {
        "C1": {
            "name": "Python"
        }
    }
    course_names = ['C1']
    while True:
        num += 1
        course = input("Kurs nomi (0): ")
        if course == '0':
            break
        courses[f'C{num}']={'name': f"{course}"}
        course_names.append(f'C{num}')
    return courses