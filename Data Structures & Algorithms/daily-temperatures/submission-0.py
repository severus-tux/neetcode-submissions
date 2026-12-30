class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        result: [int] = [0]*len(temperatures)

        if len(temperatures) <= 1:
            return result
        
        stack: list[(int,int)] = [ (temperatures[-1],len(temperatures)-1) ]
        
        for i in reversed(range(len(temperatures) - 1)):
            top, id = stack[-1]
            if temperatures[i] < top:
                result[i] = 1
                stack.append((temperatures[i],i))
            else:
                while stack and stack[-1][0] <=temperatures[i]:
                    stack.pop()
                if not stack:
                    result[i] = 0
                    stack.append((temperatures[i],i))
                else:
                    result[i] = stack[-1][1] - i
                    stack.append((temperatures[i],i))
        return result


