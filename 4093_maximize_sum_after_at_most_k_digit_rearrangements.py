class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        base_sum = 0
        gains = []
        
        for num in nums:
            base_sum += num
            
            # 1. Sort digits descending to get the maximum possible arrangement
            max_str = "".join(sorted(str(num), reverse=True))
            max_val = int(max_str)
            
            # 2. Calculate the potential increase and store it
            gain = max_val - num
            gains.append(gain)
            
        # 3. Sort the gains descending so the biggest improvements are first
        gains.sort(reverse=True)
        
        # 4. Add the original sum to the top 'k' gains
        return base_sum + sum(gains[:k])
        