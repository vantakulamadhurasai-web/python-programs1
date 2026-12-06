  #Accessing dictionary elements
student={ "Roll":101, "Name":"Rahul", "CGPA":8.8 }
Python programming
print(student["Name"])
print(student["CGPA"])

 #Adding new elements
student={  "Roll":101,  "Name":"Rahul"  }
student["Branch"]="MCA"
student["CGPA"]=8.7
print(student)

 #updating dictionary
student={  "Name":"Rahul",  "CGPA":8.4  }
student["CGPA"]=9.1
print(student)

  #Deleting elements
student={"Roll":101,  "Name":"Rahul",  "CGPA":8.9  }
del student["CGPA"]
print(student)

  #Dictionary Traversal
student={  "Roll":101,  "Name":"Rahul",  "CGPA":8.8  }
for key,value in student.items():
    print(key,"=",value) 
