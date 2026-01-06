class Solution:
    def alphabetBoardPath(self, target: str) -> str:
        def get_pos(c):
            idx = ord(c) - ord('a')
            return (idx // 5, idx % 5)
        
        result = []
        curr_row, curr_col = 0, 0
        
        for c in target:
            target_row, target_col = get_pos(c)
            
            # Move up/down and left/right
            # Special case: 'z' is at (5, 0), so we need to go left first before going down
            # and go up first before going right
            
            # Go up first (to avoid going to invalid position when coming from z)
            while curr_row > target_row:
                result.append('U')
                curr_row -= 1
            
            # Go left
            while curr_col > target_col:
                result.append('L')
                curr_col -= 1
            
            # Go right
            while curr_col < target_col:
                result.append('R')
                curr_col += 1
            
            # Go down
            while curr_row < target_row:
                result.append('D')
                curr_row += 1
            
            result.append('!')
        
        return ''.join(result)