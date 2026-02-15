groups = {
    "G1": {
        "name": "Python N10",
        "course": "C1",
        "students": ["S1", "S2"]
    }
}
group_name = input("Yangi guruh nomi (0): ")
for x in groups:
    print(groups[x]['name'])
    if group_name == groups[x]['name']:
        print(groups[x]['name'])
        print('Bunday guruh allaqachon mavjud')
    else:
        print(True)