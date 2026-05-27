students = {"max":"max 95", "emily":"emily 99", "josh":"josh 100", "wendy":"wendy 91", "jack":"jack 94"}
inpu = input("Please enter the students name : ")
for inpu in students:
    if inpu not in students:
        print("input invaild")
        exit()
    if inpu == "max":
        print(students["max"])
    if inpu == "emily":
        print(students["emily"])
    if inpu == "josh":
        print(students["josh"])
    if inpu == "wendy":
        print(students["wendy"])
    if inpu == "jack":
        print(students["jack"])
    '''pri = students.min()
    prin = (students.max())
    pr = (students.avg())'''
    