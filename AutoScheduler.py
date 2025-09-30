import Main

class AutoScheduler:
    def __init__(self):
        self.week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        self.weekly_hours = [13, 13, 13, 13, 14, 14, 13]
        self.open = 7
        self.close = 6

    def scheduler(self):
        week_length = len(self.week)
        for i in range(week_length):
            total_daily_hours = Main.DAILY_HOURS1 * 3