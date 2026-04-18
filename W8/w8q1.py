##filenames = ["report.docx", "data.csv", "presentation.pptx", "img.png"]

n = int(input("Enter number of filenames: "))
filenames = []

for i in range(n):
    name = input("Enter filename: ")
    filenames.append(name)
sorted_files = sorted(filenames, key=len)

print("Sorted by length:", sorted_files)
