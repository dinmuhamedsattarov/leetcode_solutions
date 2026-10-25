class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        n = len(nums)
        valid_count = 0
        
        for i in range(n):
            counts = {}
            seen_order = []
            
            for j in range(i, n):
                val = nums[j]
                
                if val not in counts:
                    counts[val] = 0
                    seen_order.append(val)
                counts[val] += 1
                
                k = len(seen_order)
                current_len = j - i + 1
                expected_len = k * (k + 1) // 2
                
                if current_len == expected_len:
                    is_valid = True
                    for idx in range(k):
                        if counts[seen_order[idx]] != idx + 1:
                            is_valid = False
                            break
                    
                    if is_valid:
                        valid_count += 1
                        
        return valid_count
        