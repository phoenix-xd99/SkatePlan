class Training:
    def __init__(self, date, activity, duration):
        self.date = date
        self.activity = activity
        self.duration = duration

    def show_info(self):
        print(f"Дата: {self.date}")
        print(f"Тренировка: {self.activity}")
        print(f"Продолжительность: {self.duration} мин.")


def main():
    training = Training("22.12.2026", "Фигурное катание", 60)
    training.show_info()


if __name__ == "__main__":
    main()
