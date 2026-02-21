with open("operations.txt", "w") as f:
    f.write("Hello world.....am learning file handling in python")

with open("operations.txt", "r") as file:
    print(file.read())


with open("operations.txt", "a") as file:
    file.write("\n Python is fun")