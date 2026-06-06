import numpy as np
print("Welcome to the Matrices solver")
compund = input("Do you want to compound two matrices? Y or N? ").lower()
if compund == "n":
    print("""Type '22' for 2 by 2 martix!
Type '23' for 2 by 3 martix!
Type '32' for 3 by 2 martix!
Type '33' for 3 by 3 martix!
""")
    order = int(input("What is the order of matrices you want to solve? "))
    if order == 22:
        print("""Type 'det' to find the determinant
Type 'inv' to find the inverse
Type 'eig' to find the eigen values
Type 'trans' to find the transpose
Type 'rank' to find the rank
Type 'trace' to find the trace
""")
        solution = input("What do you want to find? ").lower()
        if solution == "det":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            mtrx = np.array([[ele1, ele2], [ele3, ele4]])
            det = np.linalg.det(mtrx).round()
            print(f" The determinant is {det}")
        elif solution == "inv":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            mtrx = np.array([[ele1, ele2], [ele3, ele4]])
            inverse = np.linalg.inv(mtrx)
            print(inverse)
        elif solution == "eig":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            mtrx = np.array([[ele1, ele2], [ele3, ele4]])
            eig = np.linalg.eig(mtrx)
            print(eig)
        elif solution == "trans":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            mtrx = np.array([[ele1, ele2], [ele3, ele4]])
            transpose = mtrx.T
            print("The transpose of the matrix is")
            print(transpose)
        elif solution == "rank":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            mtrx = np.array([[ele1, ele2], [ele3, ele4]])
            rank = np.linalg.matrix_rank(mtrx)
            print(f"The transpose of the matrix is {rank}")
        elif solution == "trace":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            mtrx = np.array([[ele1, ele2], [ele3, ele4]])
            trace = np.linalg.trace(mtrx)
            print(f"The transpose of the matrix is {trace}")
        else:
            print("THIS FUNCTION IS NOT AVAILABLE!!!")
    elif order == 23:
        print("NOTE:In this order, you can't find the determinant and inverse!!")
        print("""Type 'trans' to find the transpose
Type 'rank' to find the rank
Type 'trace' to find the trace
""")
        solution2 = input("What do you want to find? ").lower()
        if solution2 == "rank":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the five input?"))
            ele6 = int(input("What is the six input?"))
            mtrx = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6]])
            rank = np.linalg.matrix_rank(mtrx)
            print(f"The transpose of the matrix is {rank}")
        elif solution2 == "trace":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the five input?"))
            ele6 = int(input("What is the six input?"))
            mtrx = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6]])
            trace = np.linalg.trace(mtrx)
            print(f"The transpose of the matrix is {trace}")
        elif solution2 == "transpose":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the five input?"))
            ele6 = int(input("What is the six input?"))
            mtrx = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6]])
            transpose = mtrx.T
            print("The transpose of the matrix is")
            print(transpose)
        else:
            print("THIS FUNCTION IS NOT AVAILABLE!!!")
    elif order == 32:
        print("NOTE:In this order, you can't find the determinant and inverse!!")
        print("""Type 'trans' to find the transpose
Type 'rank' to find the rank
Type 'trace' to find the trace
""")
        solution3 = input("What do you want to find? ").lower()
        if solution3 == "rank":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the five input?"))
            ele6 = int(input("What is the six input?"))
            mtrx = np.array([[ele1, ele2], [ele3, ele4], [ele5, ele6]])
            rank = np.linalg.matrix_rank(mtrx)
            print(f"The rank of the matrix is {rank}")
        elif solution3 == "trace":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the five input?"))
            ele6 = int(input("What is the six input?"))
            mtrx = np.array([[ele1, ele2], [ele3, ele4], [ele5, ele6]])
            trace = np.linalg.trace(mtrx)
            print(f"The trace of the matrix is {trace}")
        elif solution3 == "trans":
            print("NOTE: put the rows first then next")
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the five input?"))
            ele6 = int(input("What is the six input?"))
            mtrx = np.array([[ele1, ele2], [ele3, ele4], [ele5, ele6]])
            transpose = mtrx.T
            print("The transpose of the matrix is")
            print(transpose)
        else:
            print("THIS FUNCTION IS NOT AVAILABLE!!!")

    elif order == 33:
        print("""Type 'det' to find the determinant
Type 'inv' to find the inverse
Type 'trans' to find the transpose
Type 'eig' to find the eigen values/vectors            
Type 'rank' to find the rank
Type 'trace' to find the trace
""")
        solution4 = input("What do you want to find? ").lower()
        if solution4 == "det":
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the fifth input?"))
            ele6 = int(input("What is the six input?"))
            ele7 = int(input("What is the seventh input?"))
            ele8 = int(input("What is the eightht input?"))
            ele9 = int(input("What is the ninth input?"))
            matrx = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            det = np.linalg.det(matrx)
            print(f"The determinant of the matrix is {det}")
        elif solution4 == "inv":
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the fifth input?"))
            ele6 = int(input("What is the six input?"))
            ele7 = int(input("What is the seventh input?"))
            ele8 = int(input("What is the eightht input?"))
            ele9 = int(input("What is the ninth input?"))
            matrx = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            inverse = np.linalg.inv(matrx)
            print("The inverse of the matrix is")
            print(inverse)
        elif solution4 == "trace":
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the fifth input?"))
            ele6 = int(input("What is the six input?"))
            ele7 = int(input("What is the seventh input?"))
            ele8 = int(input("What is the eightht input?"))
            ele9 = int(input("What is the ninth input?"))
            matrx = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            trace = np.linalg.trace(matrx)
            print(f"The trace of the matrix is {trace}")
        elif solution4 == "rank":
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the fifth input?"))
            ele6 = int(input("What is the six input?"))
            ele7 = int(input("What is the seventh input?"))
            ele8 = int(input("What is the eightht input?"))
            ele9 = int(input("What is the ninth input?"))
            matrx = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            rank = np.linalg.matrix_rank(matrx)
            print(f"The rank of the matrix is {rank}")
        elif solution4 == "eig":
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the fifth input?"))
            ele6 = int(input("What is the six input?"))
            ele7 = int(input("What is the seventh input?"))
            ele8 = int(input("What is the eightht input?"))
            ele9 = int(input("What is the ninth input?"))
            matrx = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            eig_values = np.linalg.eig(matrx)
            print("The eigen values of the matrix is")
            print(eig_values)
        if solution4 == "trans":
            ele1 = int(input("What is the first input?"))
            ele2 = int(input("What is the second input?"))
            ele3 = int(input("What is the third input?"))
            ele4 = int(input("What is the fourth input?"))
            ele5 = int(input("What is the fifth input?"))
            ele6 = int(input("What is the six input?"))
            ele7 = int(input("What is the seventh input?"))
            ele8 = int(input("What is the eightht input?"))
            ele9 = int(input("What is the ninth input?"))
            matrx = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            transpose = matrx.T
            print(f"The transpose of the matrix is")
            print(transpose)
        else:
            print("THIS FUNCTION IS NOT AVAILABLE!!!")
else:
    print("""Type 'a' if is 2by2 against 2by2
Type 'b' if is 2by3 against 3by3
Type 'c' if is 3by2 against 2by3
Type 'd' if is 2by2 against 2by3
Type 'e' if is 3by3 against 3by2
Type 'f' if is 3by3 against 3by3
""")
    selection = input("Which matrices do you want to compound? ").lower()
    if selection == "a":
        print("""Type 'add' to add the matrices
Type 'sub' to subtract the matrices
Type 'mul' to multiply the matrices
""")
        operation = input("Which operation do your want to perform? ")
        if operation == "add":
            ele1 = int(input("What is the first input of matrix1?"))
            ele2 = int(input("What is the second input of matrix1?"))
            ele3 = int(input("What is the third input of matrix1?"))
            ele4 = int(input("What is the fourth input of matrix1?"))
            mtrx1 = np.array([[ele1, ele2], [ele3, ele4]])
            ele5 = int(input("What is the first input of matrix2?"))
            ele6 = int(input("What is the second input of matrix2?"))
            ele7 = int(input("What is the third input of matrix2?"))
            ele8 = int(input("What is the fourth input of matrix2?"))
            mtrx2 = np.array([[ele5, ele6], [ele7, ele8]])
            print("The sum of the matrices is")
            print(mtrx1 + mtrx2)
        elif operation == "sub":
            ele1 = int(input("What is the first input of matrix1?"))
            ele2 = int(input("What is the second input of matrix1?"))
            ele3 = int(input("What is the third input of matrix1?"))
            ele4 = int(input("What is the fourth input of matrix1?"))
            mtrx1 = np.array([[ele1, ele2], [ele3, ele4]])
            ele5 = int(input("What is the first input of matrix2?"))
            ele6 = int(input("What is the second input of matrix2?"))
            ele7 = int(input("What is the third input of matrix2?"))
            ele8 = int(input("What is the fourth input of matrix2?"))
            mtrx2 = np.array([[ele5, ele6], [ele7, ele8]])
            print("The difference of the matrices is")
            print(mtrx1 - mtrx2)
        elif operation == "mul":
            ele1 = int(input("What is the first input of matrix1?"))
            ele2 = int(input("What is the second input of matrix1?"))
            ele3 = int(input("What is the third input of matrix1?"))
            ele4 = int(input("What is the fourth input of matrix1?"))
            mtrx1 = np.array([[ele1, ele2], [ele3, ele4]])
            ele5 = int(input("What is the first input of matrix2?"))
            ele6 = int(input("What is the second input of matrix2?"))
            ele7 = int(input("What is the third input of matrix2?"))
            ele8 = int(input("What is the fourth input of matrix2?"))
            mtrx2 = np.array([[ele5, ele6], [ele7, ele8]])
            multiplication = np.matmul(mtrx1, mtrx2)
            print("The product of the matrices is")
            print(multiplication)
    elif selection == "b":
        print("Addition,subtraction is not possible. Only multiplication is possibe")
        ele1 = int(input("What is the first input of matrix1?"))
        ele2 = int(input("What is the second input of matrix1?"))
        ele3 = int(input("What is the third input of matrix1?"))
        ele4 = int(input("What is the fourth input of matrix1?"))
        ele5 = int(input("What is the fifth input of matrix1?"))
        ele6 = int(input("What is the sixth input of matrix1?"))
        mtrx1 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6]])
        ele1 = int(input("What is the first input of matrix2?"))
        ele2 = int(input("What is the second input of matrix2?"))
        ele3 = int(input("What is the third input of matrix2?"))
        ele4 = int(input("What is the fourth input of matrix2?"))
        ele5 = int(input("What is the fifth input of matrix2?"))
        ele6 = int(input("What is the sixth input of matrix2?"))
        ele7 = int(input("What is the seventh input of matrix2?"))
        ele8 = int(input("What is the eighth input of matrix2?"))
        ele9 = int(input("What is the ninth input of matrix2?"))
        mtrx2 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
        mul = np.matmul(mtrx1, mtrx2)
        print("The product of the matrices is")
        print(mul)
    elif selection == "c":
        print("Addition and subtraction is not possible. Only multiplication is possibe")
        ele1 = int(input("What is the first input of matrix1?"))
        ele2 = int(input("What is the second input of matrix1?"))
        ele3 = int(input("What is the third input of matrix1?"))
        ele4 = int(input("What is the fourth input of matrix1?"))
        ele5 = int(input("What is the fifth input of matrix1?"))
        ele6 = int(input("What is the sixth input of matrix1?"))
        mtrx1 = np.array([[ele1, ele2], [ele3, ele4], [ele5, ele6]])
        ele1 = int(input("What is the first input of matrix2?"))
        ele2 = int(input("What is the second input of matrix2?"))
        ele3 = int(input("What is the third input of matrix2?"))
        ele4 = int(input("What is the fourth input of matrix2?"))
        ele5 = int(input("What is the fifth input of matrix2?"))
        ele6 = int(input("What is the sixth input of matrix2?"))
        mtrx2 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6]])
        mul = np.matmul(mtrx1, mtrx2)
        print("The product of the matrices is")
        print(mul)
    elif selection == "d":
        print("Addition,subtraction is not possible. Only multiplication is possibe")
        ele1 = int(input("What is the first input of matrix1?"))
        ele2 = int(input("What is the second input of matrix1?"))
        ele3 = int(input("What is the third input of matrix1?"))
        ele4 = int(input("What is the fourth input of matrix1?"))
        mtrx1 = np.array([[ele1, ele2], [ele3, ele4]])
        ele1 = int(input("What is the first input of matrix2?"))
        ele2 = int(input("What is the second input of matrix2?"))
        ele3 = int(input("What is the third input of matrix2?"))
        ele4 = int(input("What is the fourth input of matrix2?"))
        ele5 = int(input("What is the fifth input of matrix2?"))
        ele6 = int(input("What is the sixth input of matrix2?"))
        mtrx2 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6]])
        mul = np.matmul(mtrx1, mtrx2)
        print("The product of the matrices is")
        print(mul)
    elif selection == "e":
        print("Addition,subtraction is not possible. Only multiplication is possibe")
        ele1 = int(input("What is the first input of matrix2?"))
        ele2 = int(input("What is the second input of matrix2?"))
        ele3 = int(input("What is the third input of matrix2?"))
        ele4 = int(input("What is the fourth input of matrix2?"))
        ele5 = int(input("What is the fifth input of matrix2?"))
        ele6 = int(input("What is the sixth input of matrix2?"))
        ele7 = int(input("What is the seventh input of matrix2?"))
        ele8 = int(input("What is the eighth input of matrix2?"))
        ele9 = int(input("What is the ninth input of matrix2?"))
        mtrx1 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
        ele1 = int(input("What is the first input of matrix2?"))
        ele2 = int(input("What is the second input of matrix2?"))
        ele3 = int(input("What is the third input of matrix2?"))
        ele4 = int(input("What is the fourth input of matrix2?"))
        ele5 = int(input("What is the fifth input of matrix2?"))
        ele6 = int(input("What is the sixth input of matrix2?"))
        mtrx2 = np.array([[ele1, ele2], [ele3, ele4], [ele5, ele6]])
        mul = np.matmul(mtrx1, mtrx2)
        print("The product of the matrices is")
        print(mul)
    elif selection == "f":
        print("""Type 'add' to add the matrices
Type 'sub' to subtract the matrices
Type 'mul' to multiply the matrices
""")
        operation2 = input("Which operation do you want to perform? ")
        if operation2 == "add":
            ele1 = int(input("What is the first input of matrix1?"))
            ele2 = int(input("What is the second input of matrix1?"))
            ele3 = int(input("What is the third input of matrix1?"))
            ele4 = int(input("What is the fourth input of matrix1?"))
            ele5 = int(input("What is the fifth input of matrix1?"))
            ele6 = int(input("What is the sixth input of matrix1?"))
            ele7 = int(input("What is the seventh input of matrix1?"))
            ele8 = int(input("What is the eighth input of matrix1?"))
            ele9 = int(input("What is the ninth input of matrix1?"))
            mtrx1 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            ele1 = int(input("What is the first input of matrix2?"))
            ele2 = int(input("What is the second input of matrix2?"))
            ele3 = int(input("What is the third input of matrix2?"))
            ele4 = int(input("What is the fourth input of matrix2?"))
            ele5 = int(input("What is the fifth input of matrix2?"))
            ele6 = int(input("What is the sixth input of matrix2?"))
            ele7 = int(input("What is the seventh input of matrix2?"))
            ele8 = int(input("What is the eighth input of matrix2?"))
            ele9 = int(input("What is the ninth input of matrix2?"))
            mtrx2 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            add = mtrx1 + mtrx2
            print("The sum of the matrices is")
            print(add)
        elif operation2 == "sub":
            ele1 = int(input("What is the first input of matrix1?"))
            ele2 = int(input("What is the second input of matrix1?"))
            ele3 = int(input("What is the third input of matrix1?"))
            ele4 = int(input("What is the fourth input of matrix1?"))
            ele5 = int(input("What is the fifth input of matrix1?"))
            ele6 = int(input("What is the sixth input of matrix1?"))
            ele7 = int(input("What is the seventh input of matrix1?"))
            ele8 = int(input("What is the eighth input of matrix1?"))
            ele9 = int(input("What is the ninth input of matrix1?"))
            mtrx1 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            ele1 = int(input("What is the first input of matrix2?"))
            ele2 = int(input("What is the second input of matrix2?"))
            ele3 = int(input("What is the third input of matrix2?"))
            ele4 = int(input("What is the fourth input of matrix2?"))
            ele5 = int(input("What is the fifth input of matrix2?"))
            ele6 = int(input("What is the sixth input of matrix2?"))
            ele7 = int(input("What is the seventh input of matrix2?"))
            ele8 = int(input("What is the eighth input of matrix2?"))
            ele9 = int(input("What is the ninth input of matrix2?"))
            mtrx2 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            subs = mtrx1 - mtrx2
            print("The difference of the matrices is")
            print(subs)
        elif operation2 == "mul":
            ele1 = int(input("What is the first input of matrix1?"))
            ele2 = int(input("What is the second input of matrix1?"))
            ele3 = int(input("What is the third input of matrix1?"))
            ele4 = int(input("What is the fourth input of matrix1?"))
            ele5 = int(input("What is the fifth input of matrix1?"))
            ele6 = int(input("What is the sixth input of matrix1?"))
            ele7 = int(input("What is the seventh input of matrix1?"))
            ele8 = int(input("What is the eighth input of matrix1?"))
            ele9 = int(input("What is the ninth input of matrix1?"))
            mtrx1 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            ele1 = int(input("What is the first input of matrix2?"))
            ele2 = int(input("What is the second input of matrix2?"))
            ele3 = int(input("What is the third input of matrix2?"))
            ele4 = int(input("What is the fourth input of matrix2?"))
            ele5 = int(input("What is the fifth input of matrix2?"))
            ele6 = int(input("What is the sixth input of matrix2?"))
            ele7 = int(input("What is the seventh input of matrix2?"))
            ele8 = int(input("What is the eighth input of matrix2?"))
            ele9 = int(input("What is the ninth input of matrix2?"))
            mtrx2 = np.array([[ele1, ele2, ele3], [ele4, ele5, ele6], [ele7, ele8, ele9]])
            cross = np.matmul(mtrx1, mtrx2)
            print("The product of the matrices is")
            print(cross)
        else:
            print("omo na you sabi oo")

  

























        
    