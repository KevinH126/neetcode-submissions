class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        groups = defaultdict(list)

        for x in strs:
            sorte = "".join(sorted(x))
            groups[sorte].append(x)
        
        return list(groups.values())