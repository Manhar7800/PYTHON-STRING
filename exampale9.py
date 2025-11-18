s1="python"

"""
0 1 2 3 4 5
P Y T H O N
-6-5-4-3-2-1
"""


#[strt:end:step]

#step-->posative forwad-->(left to right)
#step-->nagative backword<---(right to left)

s1="PYTHON"
print(s1[-1:1:-1])# strt for N end point 1(Y)
print(s1[::-1])

print(s1[-1:1:1])


# you can return a range of characters by using using the slice.
#specify the start index and the index,separated by colon,to return a part of the string
