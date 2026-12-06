# %%
from aocd import get_data

data = get_data(day=3, year=2026).split("\n")

## Part 1 

count = 0


for i in range(len(data)):
    for j in range(len(data)):
        if data[i][j]=="#": # Tree found

            for jj in range(j+1, len(data)):
                if data[i][jj]=="#":  # Tree found in same row
                    distance = jj-j  # distance between trees
                
                    # look for the other trees and check that are inside the map

                    if i+distance<len(data) and data[i+distance][j]=="#" and data[i+distance][jj]=="#":
                        count += 1
                        

print(count)

## Part 2

