"""Скрипт автоматической проверки всех 7 обязательных упражнений (Раздел 8) для Варианта Б (N = 19)."""

from __future__ import annotations

from well_series import analytics

STUDENT_N = 19


def run_all_exercises() -> None:
    base_rates = analytics.build_series_12d(STUDENT_N)
    print("\n" + "=" * 72)
    print(f"ВЫПОЛНЕНИЕ 7 ОБЯЗАТЕЛЬНЫХ УПРАЖНЕНИЙ (ВАРИАНТ Б, N = {STUDENT_N})")
    print("=" * 72)

    # Упражнение 1. Нечётная vs чётная длина ряда (проверка медианы)
    print("\n--- Упражнение 1: Нечётная vs чётная длина ряда (n = 13) ---")
    rates_odd = list(base_rates)
    rates_odd.append(60.0)
    ordered_odd = sorted(rates_odd)
    med_odd = analytics.calc_median(rates_odd)
    mid_idx = len(rates_odd) // 2
    print(f"Ряд (13 элементов): {rates_odd}")
    print(f"Отсортированный ряд (13 эл.): {ordered_odd}")
    print(f"Центральный элемент: индекс {mid_idx} (7-й по счёту) = {ordered_odd[mid_idx]:.2f}")
    print(f"Медиана calc_median(): {med_odd:.2f} м³/сут")

    # Упражнение 2. Устойчивость медианы к выбросу (Аварийный всплеск)
    print("\n--- Упражнение 2: Устойчивость медианы к выбросу (500.0 м³/сут) ---")
    rates_outlier = list(base_rates)
    rates_outlier[-1] = 500.0
    mean_before = analytics.calc_mean(base_rates)
    med_before = analytics.calc_median(base_rates)
    _, _, rng_before = analytics.calc_extremes_and_range(base_rates)

    mean_after = analytics.calc_mean(rates_outlier)
    med_after = analytics.calc_median(rates_outlier)
    _, _, rng_after = analytics.calc_extremes_and_range(rates_outlier)

    print(f"{'Показатель':<25} | {'До выброса':>12} | {'После выброса 500.0':>20} | {'Изменение':>12}")
    print("-" * 76)
    print(f"{'Среднее арифметическое':<25} | {mean_before:>12.2f} | {mean_after:>20.2f} | {mean_after - mean_before:>+12.2f}")
    print(f"{'Медиана':<25} | {med_before:>12.2f} | {med_after:>20.2f} | {med_after - med_before:>+12.2f}")
    print(f"{'Размах вариации R':<25} | {rng_before:>12.2f} | {rng_after:>20.2f} | {rng_after - rng_before:>+12.2f}")

    # Упражнение 3. Влияние ширины окна сглаживания (k = 2 против k = 5)
    print("\n--- Упражнение 3: Влияние ширины окна сглаживания (k = 2 против k = 5) ---")
    sma2_aligned = analytics.calc_sma_aligned(base_rates, 2)
    sma5_aligned = analytics.calc_sma_aligned(base_rates, 5)
    sma2_valid = [x for x in sma2_aligned if x is not None]
    sma5_valid = [x for x in sma5_aligned if x is not None]
    min2, max2, rng2 = analytics.calc_extremes_and_range(sma2_valid)
    min5, max5, rng5 = analytics.calc_extremes_and_range(sma5_valid)
    print(f"SMA(2) (число точек n-k+1 = 12-2+1 = {len(sma2_valid)}): {sma2_valid}")
    print(f"  Мин SMA(2): {min2:.2f}, Макс SMA(2): {max2:.2f}, Размах SMA(2): {rng2:.2f} м³/сут")
    print(f"SMA(5) (число точек n-k+1 = 12-5+1 = {len(sma5_valid)}): {sma5_valid}")
    print(f"  Мин SMA(5): {min5:.2f}, Макс SMA(5): {max5:.2f}, Размах SMA(5): {rng5:.2f} м³/сут")

    # Упражнение 4. Опасность сортировки «на месте» (.sort() вместо sorted())
    print("\n--- Упражнение 4: Опасность сортировки «на месте» (.sort() вместо sorted()) ---")
    corrupted_rates = list(base_rates)
    corrupted_rates.sort()
    sma3_corrupted = analytics.calc_sma_aligned(corrupted_rates, 3)
    print(f"Испорченный (отсортированный на месте) массив по дням: {corrupted_rates}")
    print(f"Искажённая SMA(3) по 'отсортированным' дням: {[x for x in sma3_corrupted if x is not None]}")

    # Упражнение 5. Суммарная добыча и доля пиковых суток
    print("\n--- Упражнение 5: Суммарная добыча и доля пиковых суток ---")
    q_sum = sum(base_rates)
    min_v, max_v, _ = analytics.calc_extremes_and_range(base_rates)
    peak_share = (max_v / q_sum) * 100.0
    print(f"Суммарная добыча за 12 суток (Q_sum): {q_sum:.2f} м³")
    print(f"Максимальный суточный дебит (8-е сутки): {max_v:.2f} м³/сут")
    print(f"Доля пиковых суток в общей добыче: {peak_share:.2f}% ({max_v:.2f} / {q_sum:.2f} * 100)")

    # Упражнение 6. Подсчёт числа суток выше среднего уровня (Фильтрация ряда)
    print("\n--- Упражнение 6: Подсчёт числа суток выше среднего уровня ---")
    days_above_mean = [idx + 1 for idx, q in enumerate(base_rates) if q > mean_before]
    print(f"Среднее значение ряда: {mean_before:.2f} м³/сут")
    print(f"Количество суток строго выше среднего: {len(days_above_mean)} из {len(base_rates)}")
    print(f"Номера этих суток: {days_above_mean}")

    # Упражнение 7. Защита от вырожденных случаев (Краевые сценарии)
    print("\n--- Упражнение 7: Защита от вырожденных случаев (k = 1, k = len(rates), k = 20) ---")
    for k_test in [1, len(base_rates), 20]:
        try:
            res = analytics.calc_sma_aligned(base_rates, k_test)
            valid_res = [x for x in res if x is not None]
            print(f"Окно k = {k_test:2d}: успешно! Число расчётных точек SMA = {len(valid_res)}, значения: {valid_res}")
        except ValueError as err:
            print(f"Окно k = {k_test:2d}: перехвачено исключение ValueError -> '{err}'")


if __name__ == "__main__":
    run_all_exercises()
