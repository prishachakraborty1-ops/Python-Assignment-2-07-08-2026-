Students = ['Shrijit','Prisha','Dibiya','Atreyee','Amit','Ankita','Ayush','Tuhin','Arin','Sushama']
marks = [78, 85, 92, 67, 88, 74, 85, 90, 69, 85]
average = sum(marks) / len(marks)
print("Average Marks =", average)
count = 0
for mark in marks:
    if mark > average:
        count = count + 1

print("Students scoring more than average =", count)
max_mark = marks[0]
max_count = 0

for mark in marks:
    current_count = marks.count(mark)
    if current_count > max_count:
        max_count = current_count
        max_mark = mark

print("Marks scored by maximum students =", max_mark)
print("Number of students who scored", max_mark, "=", max_count)