class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        liste = [[] for i in range(len(nums)+1)]

        counts = Counter(nums)

        for x, count in counts.items():
            liste[count].append(x)
        
        output = []
        for i in range(len(liste)-1,-1,-1):
            curr = liste[i]
            n = len(curr)
            j = 0
            while j < n and k > 0:
                output.append(curr[j])
                j+=1
                k-=1
        return output