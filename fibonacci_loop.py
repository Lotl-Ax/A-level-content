terms = 10
i = 0  #index
m = 0  #previous item
p = 0  #second previous item

while i <= 10:
    if i <= 1:
        print(i)
        p = m
        m = i
        i+=1

    else:
        print(p+m)
        p = m
        m = i
        i += 1