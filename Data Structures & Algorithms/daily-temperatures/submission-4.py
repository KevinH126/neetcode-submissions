class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                diff = i - stack[-1]
                output[stack[-1]] = diff
                stack.pop()
            stack.append(i)
        return output

                