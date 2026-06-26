class Pipeline:
    def __init__(self, deals):
        self.deals = deals

    def total_revenue(self):
        return round(sum(d.value for d in self.deals if d.is_won()), 2)

    def total_deals(self):
        return len(self.deals)

    def won_deals(self):
        return [d for d in self.deals if d.is_won()]

    def win_rate(self):
        if not self.deals:
            return 0.0
        return round(len(self.won_deals()) / len(self.deals) * 100, 1)

    def avg_deal_value(self):
        won = self.won_deals()
        if not won:
            return 0.0
        return round(sum(d.value for d in won) / len(won), 2)

    def avg_deal_duration(self):
        won = self.won_deals()
        if not won:
            return 0
        return round(sum(d.duration_days() for d in won) / len(won), 1)

    def deals_by_stage(self):
        stages = {}
        for d in self.deals:
            stages[d.stage] = stages.get(d.stage, 0) + 1
        return stages

    def revenue_by_rep(self):
        reps = {}
        for d in self.won_deals():
            reps[d.rep_name] = reps.get(d.rep_name, 0) + d.value
        return reps

    def deals_by_rep(self):
        reps = {}
        for d in self.deals:
            reps[d.rep_name] = reps.get(d.rep_name, 0) + 1
        return reps