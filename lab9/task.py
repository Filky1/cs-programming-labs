import math
def analyze(levels, threshold):
    min_l = max_l = levels[0]
    total_q = 0.0
    loud = 0
    first = last = best_start = best_end = None
    cur_len = best_len = 0
    cur_q = best_q = 0.0

    for i in range(len(levels)):
        x = levels[i]
        if x < min_l:
            min_l = x
        if x > max_l:
            max_l = x

        q = 10 ** (x / 10)
        total_q += q

        if x >= threshold:
            loud += 1
            if first is None:
                first = i
            last = i
            cur_len += 1
            cur_q += q
            if cur_len > best_len:
                best_len = cur_len
                best_start = i - cur_len + 1
                best_end = i
                best_q = cur_q
        else:
            cur_len = 0
            cur_q = 0.0

    total_leq = 10 * math.log10(total_q / len(levels))
    best_leq = 10 * math.log10(best_q / best_len) if loud > 0 else None
    return (
        min_l,
        max_l,
        total_leq,
        loud,
        first,
        last,
        best_start,
        best_end,
        best_leq,
    )
def main():
    threshold = float(input())
    line = input().strip()
    if not line:
        print("Нет записи")
        return

    levels = [float(x) for x in line.split()]
    min_l, max_l, total_leq, loud, first, last, start, end, best_leq = analyze(
        levels, threshold
    )

    print(f"Уровень: от {min_l:.1f} до {max_l:.1f} дБ")
    print(f"Эквивалентный уровень записи: {total_leq:.1f} дБ")
    print(f"Громких секунд: {loud}")
    if loud == 0:
        print(
            "Первая громкая секунда: нет\nПоследняя громкая секунда: нет\nСамый длинный фрагмент: нет\nЭквивалентный уровень фрагмента: нет"
        )
    else:
        print(
            f"Первая громкая секунда: {first}\nПоследняя громкая секунда: {last}\nСамый длинный фрагмент: {start}-{end}\nЭквивалентный уровень фрагмента: {best_leq:.1f} дБ"
        )
main()

