courses = {
        "C1": {
            "name": "Python"
        }
    }

teachers = {
        "T1": {
            "name": "Temur",
            "course": "C1"
        }
    }

groups = {
    "G1": {
        "name": "Python N10",
        "course": "C1",
        "students": ["S1", "S2"]
    }
}

students = {
    "S1": {
        "name": "Ali",
        "group": "G1"
    }
}



def create_course():
    num = 1
    while True:
        blank_course = {}
        num += 1
        course_name = input("Kursda nima o'rganiladi (0): ")
        if course_name == '0':
            main()
        # if course_name.lower() == 'view':
        #     for k,v in courses.items():
        #         print(f"{k} kursida {v['name']} o'rganiladi.")
        blank_course['name']=course_name
        courses[f"C{num}"]=blank_course
        answer = int(input("0 to main: "))
        while answer != 0:
            answer = int(input("0 to main: "))
        else:
            main()

def add_teacher():
    num = 1
    while True:
        num += 1
        blank_teacher = {}
        teacher_name = input("Yangi ustozning ismi (0): ")
        if teacher_name == '0':
            main()
        for k, v in courses.items():
            print(f"{k} kursida {v['name']} o'rganiladi.")
        which_course = input("Qaysi kursda dars o'tadi: ")
        if not which_course in courses:
            print("Bunday kurs mavjud emas.")
        else:
            blank_teacher['name']=teacher_name
            blank_teacher['course']=which_course
            teachers[f"T{num}"]=blank_teacher
        answer = int(input("0 to main: "))
        while answer != 0:
            answer = int(input("0 to main: "))
        else:
            main()

def create_groups():
    num = 1
    while True:
        blank_group = {}
        num += 1
        group_name = input("Yangi guruh nomi (0): ")
        if group_name == '0':
            break
        if group_name in groups:
            print('Bunday guruh allaqachon mavjud')
            create_groups()
        for k, v in courses.items():
            print(f"{k} kursida {v['name']} o'rganiladi.")
        in_which_course = input("Qaysi kursga kiritilsin: ")
        while not in_which_course in courses.keys():
            print("Bunday kurs mavjud emas!")
            in_which_course = input("Qaysi kursga kiritilsin: ")
        else:
            n = 0
            student_list = []
            while True:
                n+=1
                student_id = input(f"{n}-student ID raqamini kiriting: ")
                while not student_id in students:
                    print("Bunday student ID raqami mavjud emas.")
                    student_id = input(f"{n}-student ID raqamini kiriting: ")
                else:
                    student_list.append(student_id)
                    blank_group['name'] = group_name
                    blank_group['course'] = in_which_course
                    blank_group['students'] = student_list
                groups[f"G{num}"]=blank_group
                print("Guruh muvaffaqiyatli yaratildi!")
                answer = int(input("0 to main: "))
                while answer != 0:
                    answer = int(input("0 to main: "))
                else:
                    main()

def add_students():
    num = 1
    while True:
        blank_student = {}
        num += 1
        student_name = input("Student ismi (0): ")
        if student_name == '0':
            main()
        in_which_group = input("Qaysi guruhga qo'shiladi: ")
        while not in_which_group in groups:
            print("Bunday guruh mavjud emas.")
            in_which_group = input("Qaysi guruhga qo'shiladi (0): ")
            if in_which_group == '0':
                main()
        else:
            blank_student['name']=student_name
            blank_student['group']=in_which_group
            students[f"S{num}"]=blank_student
        answer = int(input("0 to main: "))
        while answer != 0:
            answer = int(input("0 to main: "))
        else:
            main()




def main():
    answer = int(input(f"""
1. Kurs yaratish
2. Guruh yaratish
3. Ustoz qo'shish
4. O'quvchi qo'shish
5. Baholash tizimi
Tanlang: """))
    match answer:
        case 1: print(create_course())
        case 2: print(create_groups())
        case 3: print(add_teacher())
        case 4: print(add_students())
        case 0: main()
    return answer
print(main())