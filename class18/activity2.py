names = ["ben", "mrm", "sas"]

count = 0
for item in names:
    if item[0] == item[-1]:
        count = count+1

print(count)