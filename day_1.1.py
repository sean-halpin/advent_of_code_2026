from pathlib import Path

path = Path(__file__).with_suffix(".txt")

#  Count ids in list
id_counter = {}
with path.open(encoding="utf-8") as file:
    for line in file:
        id = int(line.rstrip("\n"))
        value = id_counter.get(id)
        if value is not None: 
            id_counter[id] = value + 1
        else:
            id_counter[id] = 1
            
# Sort Ids
sorted_items = sorted(id_counter.items(), key=lambda item: item[1], reverse=True)
# Take top 3
top_three = sorted_items[0:3]
# print
print(top_three)
acc = 1
for entry in top_three:
    acc = acc * entry[0]
    print(acc, entry[0])
# print acc
print(acc)