class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = dict()
        for i in strs:
            def_key = "".join(sorted(i))
            dic[def_key] = dic.get(def_key,[]) + [i]
        
        res=list()
        for i,j in dic.items():
            res.append(j)
        
        return res
        