numb = int(input("Enter the number of people: "))
height = input("enter the height separated with space: ")
sum_height = 0
count = 0
height_list = (height.split())
for i in range(0, 5):
    height_list[i] = int(height_list[i])
    print(height_list[i], end=",")
    sum_height += height_list[i]
    count += 1
print(f"\n sum = {sum_height} \n count = {count}")
avg = (round(sum_height/count))
print(f"average = {avg}cm")

