class Solution:
    
    def finishTime(self, init_position: int, speed: int, target:int) -> float:
        return (target-init_position)/speed

    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleet = 0
        cars_info = sorted([(pos,i, self.finishTime(pos, speed[i], target)) for i, pos in enumerate(position)], reverse=True)
        if not cars_info:
            return 0
        
        fleet = 1
        throttle = cars_info[0][2] # Throttle time

        for i in range(len(cars_info) - 1):
            if cars_info[i+1][2] > throttle:
                fleet = fleet + 1
                throttle = cars_info[i+1][2]
        return fleet
