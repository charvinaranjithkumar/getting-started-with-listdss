a = ["mom", "dad", "aunty", "sweetheart", "bob", "mam", "choco", "Python"]
count = 0
for word in a:
    if len(word) >= 2 and word[0] == word[-1]:
        count += 1
print("Number of strings with length >= 2 and first & last characters the same: ",count)

