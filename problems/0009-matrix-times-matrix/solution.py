def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:

    if len(a[0]) != len(b):
        return -1
    
    result = []
    for row in a: # row1:[1,2] , row2:[2,4]
        row_result = []
        for j in range(len(b[0])): #loop over columns
            c =0
            for i in range(len(row)): 
                c += row[i] * b[i][j]
            row_result.append(c)

        result.append(row_result)

    return result