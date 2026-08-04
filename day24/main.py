with open("my_file.txt", mode="a") as file:
    content = file.write("\nmeow")

with open("new_file.txt", mode="w") as file:
    file.write("1")