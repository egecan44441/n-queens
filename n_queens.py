def is_safe(cell,filled):
    control=True
    for i in filled:
        if cell[0]==i[0] or cell[1]==i[1] or abs(cell[0]-i[0])==abs(cell[1]-i[1]):
            control=False
            return control
    return control
def n_queens(N):
    def helper_(remaining,id,lst=[]):
        if remaining==0:
            return lst
        r=id//N
        c=id%N
        if r>N-1 or c>N-1:
            return False
        for i in range(id,id+N): 
            r=i//N
            c=i%N       
            if is_safe((r,c),lst):
                lst.append((r,c))
                result=helper_(remaining-1,(N*r+N),lst)
                if result!=False:
                    return lst
                else:
                    lst.pop()
        return False
    return helper_(N,0) 

def schematic(lst):
    grid=[]
    for i in range(len(lst)):
        row=list("."*len(lst))
        grid.append(row)
    for j in lst:
        grid[j[0]][j[1]]="@"
    for h in range(len(grid)):
        print(" ".join(grid[h]))


N=n_queens(int(input()))
schematic(N)




