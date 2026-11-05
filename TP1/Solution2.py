#Problem 2 : Time Converter
test_seconds = [9875, 3600, 59, 86399]
for total_seconds in test_seconds:
    hour = total_seconds // 3600
    minute = (total_seconds % 3600) // 60
    second = total_seconds % 60

    print(f"{total_seconds} seconds = {hour} h {minute} min {second} s")

check = (hour * 3600) + (minute * 60) + second
print(f"Check : {check == total_seconds}")
