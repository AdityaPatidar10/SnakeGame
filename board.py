def drawBoard(n,x,y):
    for i in range(1,n+3):
        for j in range(1,n+3):
            if i==x+1 and j ==y+1:
                print("@",end=" ")
            elif i==1 or i ==n+2 or j==1 or j==n+2:
                print("#",end=" ")
            
            else:
                print(" ",end=" ")
        print()