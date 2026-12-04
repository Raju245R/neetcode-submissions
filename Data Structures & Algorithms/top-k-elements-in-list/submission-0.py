class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = dict()
        for i in nums:
            dic[i] = dic.get(i,0) + 1
        
        tmp_arr = list()
        for i, j in dic.items():
            tmp_arr.append([j,i])
        tmp_arr.sort(reverse=True)

        res = list()
        for i in range(0,k):
            res.append(tmp_arr[i][1])
        return res
        