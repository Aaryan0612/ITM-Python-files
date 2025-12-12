with open("notes.txt", "w") as f:
    f.write("This is line 1\n")
    f.write("This is line 2")

print("file created successfully!")

with open("notes.txt", "a") as file:
    file.write("This is the new writing on line 3 ig added with the 'a' operations\n")

with open("notes.txt", "r") as files:
    content = files.read()
    print("------------File Content----------------")
    print(content)


# understand the binary functions in file handling rb etc that are use to handle the pdfs, images, videos