class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = dict()
        for i in strs:
            key = "".join(sorted(i))
            dic[key] = dic.get(key,[]) + [i]
        result = list()
        for i, j in dic.items():
            result.append(j)
        return result