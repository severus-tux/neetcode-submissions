class Solution:
    
    def finishTime(self, init_position: int, speed: int, target:int) -> float:
        return (target-init_position)/speed

    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars_info = sorted([(pos,self.finishTime(pos, s, target) ) for pos, s in zip(position,speed)],reverse=True)

        fleet = 1
        throttle = cars_info[0][1] # Throttle time

        for i in range(1,len(cars_info),1):
            if cars_info[i][1] > throttle:
                fleet += 1
                throttle = cars_info[i][1]
        return fleet



        