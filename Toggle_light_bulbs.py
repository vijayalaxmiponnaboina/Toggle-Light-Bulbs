class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        res=[False]*101
        for i in range(len(bulbs)):
            if res[bulbs[i]]==False:
                res[bulbs[i]]=True
            else:
                res[bulbs[i]]=False
        ans=[]
        for i in range(len(res)):
            if res[i]==True:
                ans.append(i)
        return ans