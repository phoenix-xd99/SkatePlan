class Schedule:
    def __init__(self):
        self.trainings = []

    def add_training(self, date, activity):
        self.trainings.append({
            "date": date,
            "activity": activity
        })

    def show_trainings(self):
        for training in self.trainings:
            print(training["date"], "-", training["activity"])


if __name__ == "__main__":
    schedule = Schedule()
    schedule.add_training("23.12.2026", "Фигурное катание")
    schedule.show_trainings()
