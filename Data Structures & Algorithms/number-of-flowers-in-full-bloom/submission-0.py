class Solution:
    def fullBloomFlowers(self, flowers: List[List[int]], people: List[int]) -> List[int]:
        
        LEFT, PERSON, RIGHT = 0, 1, 2   #Sets presedence

        lefts = [(l[0], LEFT, None) for l in flowers]
        rights = [(r[1], RIGHT, None) for r in flowers]
        visitors = [(time, PERSON, i) for i, time in enumerate(people)]

        events = lefts + rights + visitors
        events.sort(key=lambda e: (e[0],e[1])) # O((n+m)log(n+m))

        bloom = 0
        output = [0]*len(people)

        for event in events:
            if event[1] == LEFT:
                bloom += 1
            elif event[1] == RIGHT:
                bloom -= 1
            else: #PERSON
                output[event[2]] = bloom
                
        return output