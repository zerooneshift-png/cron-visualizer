"""
Cron Visualizer - Parse and display cron schedules in plain language.
"""
from datetime import datetime, timedelta
from typing import List

class CronParser:
    def __init__(self, expression: str):
        self.parts = expression.strip().split()
        self.raw = expression

    def describe(self) -> str:
        if len(self.parts) != 5: return f"Invalid: {self.raw}"
        descs = []
        for i, part in enumerate(self.parts):
            if part == "*": continue
            fields = ["minute", "hour", "day_of_month", "month", "day_of_week"]
            descs.append(f"{fields[i]}: {part}")
        return ", ".join(descs) if descs else "Every minute"

    def next_run(self, count: int = 5) -> List[str]:
        now = datetime.now()
        runs = []
        for m in range(count * 60):
            t = now + timedelta(minutes=m)
            if self._matches(t):
                runs.append(t.strftime("%Y-%m-%d %H:%M"))
                if len(runs) == count: break
        return runs

    def _matches(self, dt: datetime) -> bool:
        vals = [dt.minute, dt.hour, dt.day, dt.month, dt.weekday()]
        for i, part in enumerate(self.parts):
            if part == "*": continue
            nums = [int(x) for x in part.split(",")] if "," in part else [int(part)]
            if vals[i] not in nums: return False
        return True

if __name__ == "__main__":
    import sys
    expr = sys.argv[1] if len(sys.argv) > 1 else "0 9 * * 1-5"
    p = CronParser(expr)
    print(f"Expression: {expr}")
    print(f"Desc: {p.describe()}")
    print(f"Next: {p.next_run(3)}")
