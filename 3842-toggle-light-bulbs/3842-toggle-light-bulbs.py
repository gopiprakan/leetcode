class Solution:
    def toggleLightBulbs(self, b: list[int]) -> list[int]:
        o =set()
        for x in b:
            if  x in o:
                o.remove(x)
            else:
                o.add(x)
        return sorted(o)
