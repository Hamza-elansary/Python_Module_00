def ft_count_harvest_recursive():
    day = int(input("Days until harvest: "))

    def count_days(current: int):
        if current > day:
            print("Harvest time!")
            return
        print(f"Day {current}")
        count_days(current + 1)
    count_days(1)