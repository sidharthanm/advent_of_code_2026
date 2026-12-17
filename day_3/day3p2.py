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

    res = 0
    SIDE = len(forest)
    copy = trees.copy()
    visited = set()


    def opposite(point, tree):
        
        pr,pc =  point
        tr,tc = tree
        
        abs_diff  = (abs(pr-tr),abs(pc-tc))

        return ((pr+abs_diff[1],pc+abs_diff[0]) in trees) and ((tr+abs_diff[1],tc+abs_diff[0]) in trees)
        
            

    def checker(point):
        cur = 0
        pr,pc = point
        for tree in trees:
            tr , tc = tree
            if  not ((tc>pc or tr<pr) or ( pr == tr and tc<pc ) or (pr==tr and pc==tc)):
                
                if opposite(point, tree):
                    cur+=1 
        return cur

    # while copy:
    #     tree = copy.pop()
    #     for other in trees:
    #      pass

    res = 0
    
    for row in range(SIDE):
        for column in range(SIDE): 
            if forest[row][column] == "#":
                res+= checker((row,column))
    print((0,6) in trees, (0,5) in trees)
    print(res)


