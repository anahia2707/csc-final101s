#ethan
class DrinkingInfo:
    def __init__(self, category, year, term, metric, group, time, percentage):
        self.category = category.strip()
        self.year = year.strip()
        self.term = term.strip()
        self.metric = metric.strip()
        self.group = group.strip()
        self.time = time.strip()
        self.percentage = float(percentage)

    def __repr__(self):
        return (
            "Category: {}\n"
            "Year: {}\n"
            "Term: {}\n"
            "Metric: {}\n"
            "Group: {}\n"
            "Number of times: {}\n"
            "Percentage: {}\n"
        ).format(
            self.category, self.year, self.term, self.metric, self.group, self.time, self.percentage
        )

    def to_one_line(self) -> str:
        #one-line version for reports.
        return f"{self.year} {self.term} | {self.category} | {self.group} | {self.time} -> {self.percentage}%"