# %%
from aocd import get_data
from collections import OrderedDict

data = get_data(day=1, year=2026)
lines = data.splitlines()
count_dict = {num: lines.count(num) for num in set(lines)}


## Part 1

ordered_count_dict = {k:v for k,v in sorted(count_dict.items(), key=lambda item: item[1], reverse=True)}

id1, id2, id3 = [int(k) for k in list(ordered_count_dict.keys())[:3]]

res = id1 * id2 * id3

print(res)


## Part 2

ordered_count_dict = {k:v for k,v in sorted(count_dict.items(), key=lambda item: item[1])}

id1, id2, id3 = [int(k) for k in list(ordered_count_dict.keys())[:3]]

res = id1 * id2 * id3

print(res)

