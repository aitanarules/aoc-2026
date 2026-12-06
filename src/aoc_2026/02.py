
# %%
from aocd import get_data

data = get_data(day=2, year=2026)

## Part 1
dic = {"r":1, "o":2, "y":3, "g":4, "b":5, "v":6}

prev = 1
res1 = 0
for coord in data:
    if prev==dic[coord]:
        res1+=6
    elif prev>dic[coord]:
        res1+=6-(prev-dic[coord])
    else:
        res1+=dic[coord]-prev
    prev=dic[coord]

print(res1) 

## Part 2

res2 = 0
r_count = data.count("r")
o_count = data.count("o")
y_count = data.count("y")
g_count = data.count("g")
b_count = data.count("b") # nulo
v_count = data.count("v")

print

if r_count:
    res2+=r_count*6

    if v_count:
        res2+= 5
        res2+=(v_count-1)*6

        if b_count:
            res2+= 5
            res2+=(b_count-1)*6
        else:

            if g_count:
                res2+=4
                res2+=(g_count-1)*6
                
                if y_count:
                    res2+=5
                    res2+=(y_count-1)*6

                    if o_count:
                        res2+=5
                        res2+=(o_count-1)*6
    elif b_count:
        res2+= 5
        res2+=(b_count-1)*6

        if g_count:
            res2+=5
            res2+=(g_count-1)*6
            
            if y_count:
                res2+=5
                res2+=(y_count-1)*6

                if o_count:
                    res2+=5
                    res2+=(o_count-1)*6

print(res2)




# %%
