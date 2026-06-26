class Deal:
    def __init__(self, deal_id, name, stage, value, rep_name, date_created, date_closed=None):
        self.deal_id = deal_id
        self.name = name
        self.stage = stage
        self.value = float(value)
        self.rep_name = rep_name
        self.date_created = date_created
        self.date_closed = date_closed

    def duration_days(self):
        if self.date_closed and self.date_created:
            try:
                from datetime import datetime
                fmt = "%Y-%m-%d"
                d1 = datetime.strptime(self.date_created, fmt)
                d2 = datetime.strptime(self.date_closed, fmt)
                return max((d2 - d1).days, 0)
            except:
                return 0
        return 0

    def is_won(self):
        return self.stage.strip().lower() == "won"

    def to_dict(self):
        return {
            "deal_id": self.deal_id,
            "name": self.name,
            "stage": self.stage,
            "value": self.value,
            "rep_name": self.rep_name,
            "date_created": self.date_created,
            "date_closed": self.date_closed,
            "duration_days": self.duration_days(),
            "is_won": self.is_won()
        }