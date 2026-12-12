class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = dict()
        for i in nums:
            dic[i] = dic.get(i,0) + 1
        tmp_list = list()
        for i, j in dic.items():
            tmp_list.append([j,i])
        tmp_list.sort(reverse=True)
        result = list()
        for i in range(0,k):
            result.append(tmp_list[i][1])
        return result