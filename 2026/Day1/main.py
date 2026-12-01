# with open("example.txt", "r") as data:
#     data_list = data.read().splitlines()


with open("input.txt", "r") as data:
    data_list = data.read().splitlines()

total = {}
data_set = set(data_list)
for item in data_set:
    total[item] = data_list.count(item)

counts = []
for key, value in total.items():
    counts.append(value)

counts.sort(reverse=True)

top_three = counts[:3]
prod = 1
for key, value in total.items():
    if value in top_three:
        prod *= int(key)

print(f"Product of top three counts: {prod}")


bottom_three = counts[-3:]
prod = 1
for key, value in total.items():
    if value in bottom_three:
        prod *= int(key)

print(f"Product of bottom three counts: {prod}")
