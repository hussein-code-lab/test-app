# import time

# my_time = int(input("Enter Your Time As Seconds: "))

# for x in range(my_time, 0, -1):
#     seconds = x % 60
#     minutes = int(x / 60) % 60
#     hours = int(x / 3600)
#     print(f"{hours:02}:{minutes:02}:{seconds:02}")
#     time.sleep(1)


# ********** Nested Loop ********** #

# rows = int(input("Enter Rows Number: "))
# columns = int(input("Enter Columns Number: "))
# symbol = input("Enter Symbol to use: ")

# for r in range(rows):
#     for c in range(columns):
#         print(symbol, end="")
#     print()