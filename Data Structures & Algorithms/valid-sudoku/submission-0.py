class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # # 2 Dictionaries to hash numbers to row and column 
        # #   if duplicate values in row and column return false 
        rowDict = [set() for _ in range(9)]
        colDict = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]

        for row in range(9):
            for col in range(9):
                num = board[row][col]
                if num == ".":
                    continue
                
                box = (row // 3) * 3 + (col // 3)

                if num in rowDict[row] or num in colDict[col] or num in boxes[box]:
                    return False

                rowDict[row].add(num)
                colDict[col].add(num)
                boxes[box].add(num) 
        return True