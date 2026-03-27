from typing import Dict, Tuple, List
from openpyxl import Workbook
from io import BytesIO




def generate_excel(stats: Dict[str, Tuple[int, List[int]]]) -> bytes:
    """
    Генерирует Excel-файл с тремя столбцами: словоформа, общее количество, список по строкам
    """
    wb = Workbook(write_only=True)
    ws = wb.create_sheet()
    ws.append(["словоформа", "кол-во во всём документе", "кол-во в каждой строке"])

    for lemma, (total, line_counts) in stats.items():
        line_counts_str = ",".join(str(c) for c in line_counts)
        ws.append([lemma, total, line_counts_str])

    output = BytesIO()
    wb.save(output)
    return output.getvalue()