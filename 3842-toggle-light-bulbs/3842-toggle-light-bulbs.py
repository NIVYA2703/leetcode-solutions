class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on_bulbs: set[int] = set()

        for bulb in bulbs:
            if bulb in on_bulbs:
                on_bulbs.remove(bulb)
            else:
                on_bulbs.add(bulb)

        return sorted(on_bulbs)
        