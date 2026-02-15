import random
def create_student_id():
    created_ids = []
    com_id = ''
    nums = [0,1,2,3,4,5,6,7,8,9]
    while len(com_id)<6:
        num = random.choice(nums)
        com_id += str(num)
    while com_id in created_ids:
        num = random.choice(nums)
        com_id += str(num)
    created_ids.append(com_id)
    # digit_id = int(com_id)
    return com_id

def create_teacher_id():
    created_ids = []
    com_id = ''
    nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    while len(com_id) < 4:
        num = random.choice(nums)
        com_id += str(num)
    while com_id in created_ids:
        num = random.choice(nums)
        com_id += str(num)
    created_ids.append(com_id)
    # digit_id = int(com_id)
    return com_id