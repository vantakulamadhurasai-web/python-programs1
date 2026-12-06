def total_marks(*marks):
    return sum(marks)
def show_info(**details):
    for k, v in details.items():
         print(k,"=",v)
total_marks=80,75,82
show_info(name="Ravi",cours="MCA")
print(total_marks[1])
