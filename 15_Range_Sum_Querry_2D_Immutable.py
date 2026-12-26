# a matrix is given and coordinates of top leftmost and bottom rightmost are given and we have to find its sum, we can use prefix sum technique to find the sum of elements in the given coordinates in O(1) time complexity. So what we do here is we create a new matrix called sumMat which will store the prefix sum of each element in the original matrix and then we can use this sumMat to find the sum of elements in the given coordinates in the original matrix  by using finding the overall sum of elements in the rectangle formed by the given coordinates and then subtracting the sum of elements in the rectangles formed by the top leftmost and bottom rightmost coordinates and then adding the sum of elements in the rectangle formed by the top leftmost and bottom rightmost coordinates to get the final sum of elements in the given coordinates. we are taking this approach because we can find the sum of elements in the given coordinates in O(1) time complexity using this approach and we can create the sumMat in O(m*n) time complexity where m is the number of rows and n is the number of columns in the original matrix.
class NumMatrix: # class to find sum of elements in the given coordinates in the matrix . 

    def __init__(self, matrix: list[list[int]]): # constructor to initialize the sumMat matrix which will store the prefix sum of each element in the original matrix.
        rows,cols=len(matrix),len(matrix[0]) # rows and columns initialized as rows are euqal to length of the matrix and columns are euqal to length of first row.
        self.sumMat=[[0]*(cols+1)for i in range(rows+1)] # initializing prefix matrix by creating additional row at the top and column at the left to be removed later and adding zeros in all positions.

        for r in range(rows): # for loop with variable r  to traverse rows of the matrix.
            prefix=0 # prefix set to zero for each row because we will be adding the elements of the row to it and then adding it to the sumMat matrix.
            for c in range(cols): # for loop using variable c to traverse columns
                prefix+=matrix[r][c] # updating prefix matrix by adding the elements of the row to it.
                above=self.sumMat[r][c+1] # getting the sum of elements above the current element in the sumMat matrix to be added to the prefix sum of the current row.
                self.sumMat[r+1][c+1]=prefix+above # updating the sumMat matrix by adding the prefix sum of the current row and the sum of elements above the current element in the sumMat matrix to get the prefix sum of the current element in the original matrix.
        

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int: # func to find the sum of elements in the given coordinates in the original matrix of given coordinates.
        row1,col1,row2,col2=1+row1,1+col1,1+row2,1+col2 # updating the coordinates of the given coordinates to be used in the sumMat matrix because we have added an additional row at the top and column at the left to be removed later and adding zeros in all positions.
        bottomRight = self.sumMat[row2][col2] # getting the sum of elements in the rectangle formed by the given coordinates in the sumMat matrix.
        above= self.sumMat[row1-1][col2] # getting the sum of elements formed above the rectangle formed by the given coordinates in the sumMat matrix.
        left=self.sumMat[row2][col1-1] # getting the sum of elements formed left of the rectangle formed by the given coordinates in the sumMat matrix.
        topleft=self.sumMat[row1-1][col1-1] # getting the sum of elements formed above and left of the rectangle formed by the given coordinates in the sumMat matrix.
        return bottomRight - above - left + topleft # returning the sum of elements in the rectangle formed by the given coordinates in the original matrix by using the sumMat matrix to find the sum of elements in the rectangle formed by the given coordinates and then subtracting the sum of elements in the rectangles formed by the top leftmost and bottom rightmost coordinates and then adding the sum of elements in the rectangle formed by the top leftmost and bottom rightmost coordinates to get the final sum of elements in the given coordinates.

#time complexity overall is O(m*n) because we are traversing the entire matrix to create the sumMat matrix and then we can find the sum of elements in the given coordinates in O(1) time complexity using this approach.
#space complexity overall is O(m*n) because we are creating a new matrix called sumMat which will store the prefix sum of each element in the original matrix and then we can use this sumMat to find the sum of elements in the given coordinates in the original matrix  by using finding the overall sum of elements in the rectangle formed by the given coordinates and then subtracting the sum of elements in the rectangles formed by the top leftmost and bottom rightmost coordinates and then adding the sum of elements in the rectangle formed by the top leftmost and bottom rightmost coordinates to get the final sum of elements in the given coordinates.


# Your NumMatrix object will be instantiated and called as such:
# obj = NumMatrix(matrix)
# param_1 = obj.sumRegion(row1,col1,row2,col2)
sol=NumMatrix([[3,0,1,4,2],[5,6,3,2,1],[1,2,0,1,5],[4,1,0,1,7],[1,0,3,0,5]])
print(sol.sumRegion(2,1,4,3))