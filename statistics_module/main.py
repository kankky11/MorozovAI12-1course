#   1.
# import statistics
# temp = [-15, -5, -3, -6, -8, -1, -12]
# print("Температура за неделю: -15, -5, -3, -6, -8, -1, -12")
# median_temp = statistics.median(temp)
# mode_temp = statistics.mode(temp)
# print(f"Медианная температура: {median_temp}. Самая частая температура: {mode_temp}.")
# #////////////////////////////////Аналогичный вариант/////////////////////////////////////////
# print("Температура за неделю: -15, -5, -3, -6, -8, -1, -12"
#     f"\nМедианная температура: {statistics.median([-15, -5, -3, -6, -8, -1, -12])}. Самая частая температура: {statistics.mode([-15, -5, -3, -6, -8, -1, -12])}."
#     )


# #   2.
# import math
# import statistics
# price = [250, 240, 249, 350, 400, 239, 359, 249, 199, 289, 399, 299, 450, 430]
# mean_price = statistics.mean(price)
# median_price = statistics.median(price)
# mode_price = statistics.mode(price)
# print(f"Средняя стоимость на 14 кофеен: {math.ceil(mean_price)}")
# print(f"Медианная стоимость на 14 кофеен: {math.ceil(median_price)}")
# print(f"Наиболее часто встречаемая стоимость на 14 кофеен: {mode_price}")

# #   3.
# import statistics
# time = []
# def road_to_college():
#     for day in range(10):
#         time.append(float(input("Введите время (минуты): ")))
# road_to_college()
# time_mean = statistics.mean(time)
# time_median = statistics.median(time)
# print(f"Среднее время: {time_mean:.2f}")
# print(f"Медианное время: {time_median:.2f}")

# # Медианное значение будет лучше отображать ситауцию и время


#   4.
import statistics
time = []
def sleep_time():
    for day in range(10):
        time.append(float(input("Введите время (часы): ")))
sleep_time()
time_mean = statistics.mean(time)
if 7 <= time_mean <= 9:
    print(f"Хватает сна. Среднее время сна: {time_mean} (ч)")
else:
    print(f"Сна недостаточно. Среднее время сна: {time_mean} (ч)")