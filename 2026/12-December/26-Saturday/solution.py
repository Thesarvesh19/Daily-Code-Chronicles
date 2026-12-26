class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        state = [0] * 101
        
        for bulb in bulbs:
            state[bulb] ^= 1
            
        return [i for i, is_on in enumerate(state) if is_on]
