from datetime import datetime
class Solution:
    def daysBetweenDates(self, date1: str, date2: str) -> int:
        first=datetime.fromisoformat(date1)
        second=datetime.fromisoformat(date2)
        return abs((second-first).days)