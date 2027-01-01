class Solution:
    def trap(self, height: List[int]) -> int:
        stack = []  # Monotonic
        water = 0
        for h in height:
            if not stack or stack[-1][0] > h:
                stack.append([h, 1])  # block of height h, width 1
            elif stack[-1][0] == h:
                stack[-1][1] += 1  # Increment width of the previous block
            else:
                brim = min(stack[0][0], h)
                width = 0
                while stack and stack[-1][0] <= brim:
                    cur_h, cur_w = stack.pop()
                    width += cur_w
                    water += (brim - cur_h) * cur_w

                stack.append([h, width + 1])
        return water