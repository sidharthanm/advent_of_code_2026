"""
with open("input_day_3.txt", "r") as f:
    trees =  set()
    forest = []
    tmpi,tmpx =0,0
    for i in f:
    
        forest.append([])
        for x in i:
            if x != "\n":
                forest[-1].append(x)
                if x == "#":
                    trees.add((tmpi,tmpx))
            tmpx+=1
        tmpi+=1
        tmpx = 0

    def checker(start,end):
        start_height,start_width = start
        end_height,end_width = end
        return (forest[start_height][end_width] =="#") and (forest[end_height][start_width]== "#")
    
    SIDE = len(forest)
    tracker = 0

    for height in range(SIDE):
        for width in range(SIDE):
            if forest[height][width] == "#":
                tmpi,tmpx =height+1,width+1
                while tmpi<SIDE and tmpx<SIDE:
                    if forest[tmpi][tmpx] == "#":
                        tracker+= 1 if checker((height,width),(tmpi,tmpx)) else 0
                    tmpi+=1
                    tmpx+=1

    for i in forest:
        print(''.join(i))
    print(tracker)


            
"""
    

