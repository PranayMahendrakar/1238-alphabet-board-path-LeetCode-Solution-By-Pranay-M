class Solution:
    def alphabetBoardPath(self, target: str) -> str:
        result = []
        curr_row, curr_col = 0, 0
        
        for c in target:
            idx = ord(c) - ord('a')
            target_row, target_col = idx // 5, idx % 5
            
            # Move up/down first for 'z' edge case, move left before down
            if target_row < curr_row:
                result.append('U' * (curr_row - target_row))
            if target_col < curr_col:
                result.append('L' * (curr_col - target_col))
            if target_col > curr_col:
                result.append('R' * (target_col - curr_col))
            if target_row > curr_row:
                result.append('D' * (target_row - curr_row))
            
            result.append('!')
            curr_row, curr_col = target_row, target_col
        
        return ''.join(result)