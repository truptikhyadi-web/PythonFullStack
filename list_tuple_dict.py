Students=[{"Name":"sonu","Roll":101,"Subject":"python","Marks":250},
          {"Name":"anil","Roll":102,"Subject":"os","Marks":200},
          {"Name":"asha","Roll":103,"Subject":"dbms","Marks":200}]
print(Students)
print("all students:")
for student in Students:
    print(student)
highest_marks=Students[0]
for student in Students:
    if student["marks"]>highest_marks["marks"]:
        highest_marks=student
print("highest_marks:",highest_marks["name"],"marks:",highest_marks["marks"])
        




              




