from typing import AsyncGenerator, Dict, Tuple, List
from services.lemmatizer import lemmatize




async def collect_statistics(
    lines: AsyncGenerator[str, None],
) -> Dict[str, Tuple[int, List[int]]]:
    """
    Собирает частотную статистику: для каждой леммы — общее количество и список вхождений по строкам
    """
    stats: Dict[str, Tuple[int, List[int]]] = {}
    line_index = 0

    async for line in lines:
        line_counts: Dict[str, int] = {}
        words = line.split()
        for word in words:
            if not word:
                continue
            lemma = lemmatize(word.lower())
            line_counts[lemma] = line_counts.get(lemma, 0) + 1

        for lemma, count in line_counts.items():
            if lemma in stats:
                total, line_counts_list = stats[lemma]
                while len(line_counts_list) <= line_index:
                    line_counts_list.append(0)
                line_counts_list[line_index] = count
                stats[lemma] = (total + count, line_counts_list)
            else:
                line_counts_list = [0] * line_index + [count]
                stats[lemma] = (count, line_counts_list)
        line_index += 1

    for lemma, (total, line_counts_list) in stats.items():
        while len(line_counts_list) < line_index:
            line_counts_list.append(0)
        stats[lemma] = (total, line_counts_list)

    return stats