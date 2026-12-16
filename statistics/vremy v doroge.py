# import statistics

# def time_road():
#     times = []

#     for i in range (10):
#         time = int(input("введите число дороги:"))
#         times.append(time)

#     print("среднее время:", statistics.mean(times))
#     print("медианное время:", statistics.median(times))

# time_road()



import statistics
time = [8.5, 4.0, 9.0, 5.5, 8.0, 3.5, 7.5, 9.5, 4.5, 8.0]
mean_sleep = statistics.mean(time)
print(f"среднее время сна:{mean_sleep}")
