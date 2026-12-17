with open("input_day_2.txt","r") as f:
    l = 0
    path = "roygbv"
    path = {"r":1,"o":2,"y":3,"g":4,"b":5,"v":6}
    prev = "r"

    order = "rvbgyo"
    inp = []
    for x in f:
        for i in x:
            if i =='\n':
                break
            inp.append(i)

    tmp = {value:key for key,value in enumerate(order)}
    inp.sort(key=lambda x: tmp[x])
    f = inp
    for x in f:
        for i in x:
            if i =='\n':
                break
            l += path[i] - path[prev] if path[i] > path[prev] else (6-path[prev])+path[i]
            prev =i
    print(l)