marks = [
    75, 80, 65, 90, 75,
    85, 70, 75, 60, 90,
    80, 75, 95, 70, 85,
    75, 65, 80, 90, 75
]

average = sum(marks) / len(marks)

print("Average marks =", average)

count = 0

for mark in marks:
    if mark > average:
        count = count + 1

print("Students scoring more than average =", count)

maximum_frequency = 0
most_scored_mark = 0

for mark in marks:
    frequency = marks.count(mark)

    if frequency > maximum_frequency:
        maximum_frequency = frequency
        most_scored_mark = mark

print("Marks scored by maximum students =", most_scored_mark)
print("Frequency =", maximum_frequency)