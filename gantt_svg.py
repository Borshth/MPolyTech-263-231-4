#!/usr/bin/env python3
"""
Генерация SVG-диаграммы Ганта для курсовой работы (Московский Политех).
Проект: Изготовление недоступных для покупки в РФ деталей автомобиля.
Период: 09.12.2026 — 18.12.2026.
Зависимости: только стандартная библиотека Python 3.8+
Использование: python gantt_svg.py
Результат: gantt_chart.svg
"""

from datetime import date, timedelta
from xml.sax.saxutils import escape

# ----------------------------- ДАННЫЕ ---------------------------------------
START = date(2026, 12, 9)
END = date(2026, 12, 18)

TASKS = [
    {
        "name": "Исследование проблемы и ЦА",
        "role": "Работа с ЦА",
        "owner": "Басманов К.А.",
        "start": date(2026, 12, 9),
        "end": date(2026, 12, 11),
        "color": "#4E79A7",
    },
    {
        "name": "Маркетинг и стейкхолдеры",
        "role": "Маркетинг",
        "owner": "Гибадуллин В.О.",
        "start": date(2026, 12, 10),
        "end": date(2026, 12, 12),
        "color": "#F28E2B",
    },
    {
        "name": "Реверс-инжиниринг и 3D-модель",
        "role": "Реверс-инжиниринг",
        "owner": "Баранов Д.А.",
        "start": date(2026, 12, 10),
        "end": date(2026, 12, 13),
        "color": "#59A14F",
    },
    {
        "name": "Фин. расчёт и пар. инжиниринг",
        "role": "Фин. расчёт",
        "owner": "Борщ Д.К.",
        "start": date(2026, 12, 12),
        "end": date(2026, 12, 15),
        "color": "#76B7B2",
    },
    {
        "name": "FDM-печать и испытания (MVP)",
        "role": "3D-печать",
        "owner": "Баранов Д.А.",
        "start": date(2026, 12, 14),
        "end": date(2026, 12, 16),
        "color": "#E15759",
    },
    {
        "name": "Техническая документация",
        "role": "Технический писатель",
        "owner": "Мамедов О.В.",
        "start": date(2026, 12, 15),
        "end": date(2026, 12, 17),
        "color": "#B07AA1",
    },
    {
        "name": "Управление проектом и отчёт",
        "role": "Руководство",
        "owner": "Лымар Н.А.",
        "start": date(2026, 12, 9),
        "end": date(2026, 12, 17),
        "color": "#9C755F",
    },
    {
        "name": "Презентация проекта (защита)",
        "role": "Руководство",
        "owner": "Лымар Н.А.",
        "start": date(2026, 12, 18),
        "end": date(2026, 12, 18),
        "color": "#EDC948",
    },
]

TITLE = "Диаграмма Ганта — изготовление недоступных деталей авто (09.12.2026–18.12.2026)"
SUBTITLE = "Команда проекта (Московский Политех) • Преподаватель: Бригида В.С."

# ----------------------------- ГЕОМЕТРИЯ ------------------------------------
LEFT_NAME_W = 270
LEFT_ROLE_W = 170
LEFT_OWNER_W = 150
DAY_W = 86
ROW_H = 42
HEADER_H = 56
TITLE_H = 68
PADDING = 24

# ----------------------------- РАСЧЁТЫ --------------------------------------
total_days = (END - START).days + 1

chart_left = PADDING + LEFT_NAME_W + LEFT_ROLE_W + LEFT_OWNER_W
chart_width = total_days * DAY_W
canvas_w = chart_left + chart_width + PADDING
legend_rows = (len(TASKS) + 1) // 2
legend_h = 34 + legend_rows * 26
canvas_h = PADDING + TITLE_H + HEADER_H + len(TASKS) * ROW_H + legend_h + PADDING


def x_for_day(d: date) -> float:
    return chart_left + (d - START).days * DAY_W


def row_y(i: int) -> float:
    return PADDING + TITLE_H + HEADER_H + i * ROW_H


WEEKDAYS_RU = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

# ----------------------------- SVG ------------------------------------------
parts = []
parts.append(
    f'<svg xmlns="http://www.w3.org/2000/svg" '
    f'width="{canvas_w}" height="{canvas_h}" '
    f'viewBox="0 0 {canvas_w} {canvas_h}" '
    f'font-family="Segoe UI, Arial, Helvetica, sans-serif">'
)
parts.append('<rect width="100%" height="100%" fill="#ffffff"/>')

parts.append(
    f'<text x="{canvas_w/2}" y="{PADDING + 24}" text-anchor="middle" '
    f'font-size="19" font-weight="bold" fill="#1f2937">{escape(TITLE)}</text>'
)
parts.append(
    f'<text x="{canvas_w/2}" y="{PADDING + 46}" text-anchor="middle" '
    f'font-size="13" fill="#6b7280">{escape(SUBTITLE)}</text>'
)

y_head = PADDING + TITLE_H
parts.append(
    f'<rect x="{PADDING}" y="{y_head}" '
    f'width="{LEFT_NAME_W + LEFT_ROLE_W + LEFT_OWNER_W}" '
    f'height="{HEADER_H}" fill="#f3f4f6" stroke="#d1d5db"/>'
)
for label, x_off in [
    ("Задача", 12),
    ("Роль", LEFT_NAME_W + 12),
    ("Ответственный", LEFT_NAME_W + LEFT_ROLE_W + 12),
]:
    parts.append(
        f'<text x="{PADDING + x_off}" y="{y_head + HEADER_H/2 + 5}" '
        f'font-size="13" font-weight="bold" fill="#374151">{label}</text>'
    )
    if x_off != 12:
        parts.append(
            f'<line x1="{PADDING + x_off - 10}" y1="{y_head}" '
            f'x2="{PADDING + x_off - 10}" y2="{row_y(len(TASKS))}" '
            f'stroke="#e5e7eb" stroke-width="1"/>'
        )

for i in range(total_days):
    d = START + timedelta(days=i)
    x = x_for_day(d)
    is_weekend = d.weekday() >= 5
    head_fill = "#e5e7eb" if is_weekend else "#f3f4f6"
    parts.append(
        f'<rect x="{x}" y="{y_head}" width="{DAY_W}" height="{HEADER_H}" '
        f'fill="{head_fill}" stroke="#d1d5db"/>'
    )
    parts.append(
        f'<text x="{x + DAY_W/2}" y="{y_head + 22}" text-anchor="middle" '
        f'font-size="13" font-weight="bold" fill="#111827">{d.strftime("%d.%m")}</text>'
    )
    parts.append(
        f'<text x="{x + DAY_W/2}" y="{y_head + 42}" text-anchor="middle" '
        f'font-size="11" fill="{"#b91c1c" if is_weekend else "#6b7280"}">'
        f'{WEEKDAYS_RU[d.weekday()]}</text>'
    )

for i, task in enumerate(TASKS):
    y = row_y(i)
    bg = "#ffffff" if i % 2 == 0 else "#fafafa"

    parts.append(
        f'<rect x="{PADDING}" y="{y}" '
        f'width="{LEFT_NAME_W + LEFT_ROLE_W + LEFT_OWNER_W}" '
        f'height="{ROW_H}" fill="{bg}" stroke="#e5e7eb"/>'
    )
    parts.append(
        f'<text x="{PADDING + 12}" y="{y + ROW_H/2 + 5}" '
        f'font-size="13" fill="#111827">{escape(task["name"])}</text>'
    )
    parts.append(
        f'<text x="{PADDING + LEFT_NAME_W + 12}" y="{y + ROW_H/2 + 5}" '
        f'font-size="12" fill="#4b5563">{escape(task["role"])}</text>'
    )
    parts.append(
        f'<text x="{PADDING + LEFT_NAME_W + LEFT_ROLE_W + 12}" y="{y + ROW_H/2 + 5}" '
        f'font-size="12" fill="#374151">{escape(task["owner"])}</text>'
    )

    for k in range(total_days):
        d = START + timedelta(days=k)
        cell_fill = "#f3f4f6" if d.weekday() >= 5 else bg
        parts.append(
            f'<rect x="{x_for_day(d)}" y="{y}" width="{DAY_W}" height="{ROW_H}" '
            f'fill="{cell_fill}" stroke="#e5e7eb"/>'
        )

    x1 = x_for_day(task["start"])
    x2 = x_for_day(task["end"]) + DAY_W
    bar_h = ROW_H * 0.56
    bar_y = y + (ROW_H - bar_h) / 2
    parts.append(
        f'<rect x="{x1 + 4}" y="{bar_y}" width="{x2 - x1 - 8}" '
        f'height="{bar_h}" rx="6" ry="6" fill="{task["color"]}" '
        f'stroke="#00000022" stroke-width="1"/>'
    )
    days_len = (task["end"] - task["start"]).days + 1
    text_color = "#111827" if task["color"] in ("#EDC948", "#F28E2B") else "#ffffff"
    parts.append(
        f'<text x="{(x1 + x2)/2}" y="{bar_y + bar_h/2 + 4}" '
        f'text-anchor="middle" font-size="11.5" font-weight="bold" '
        f'fill="{text_color}">{days_len} дн.</text>'
    )

for k in range(total_days + 1):
    d = START + timedelta(days=k)
    x = x_for_day(d)
    parts.append(
        f'<line x1="{x}" y1="{y_head}" x2="{x}" '
        f'y2="{row_y(len(TASKS))}" stroke="#d1d5db" stroke-width="1"/>'
    )

legend_top = row_y(len(TASKS)) + 28
parts.append(
    f'<text x="{PADDING}" y="{legend_top}" font-size="13" '
    f'font-weight="bold" fill="#374151">Условные обозначения:</text>'
)

for idx, task in enumerate(TASKS):
    col = idx % 2
    row = idx // 2
    lx = PADDING + col * (canvas_w - 2 * PADDING) / 2
    ly = legend_top + 20 + row * 26
    parts.append(
        f'<rect x="{lx}" y="{ly - 11}" width="16" height="16" rx="3" '
        f'fill="{task["color"]}" stroke="#00000022"/>'
    )
    parts.append(
        f'<text x="{lx + 24}" y="{ly + 2}" font-size="12" fill="#374151">'
        f'{escape(task["name"])} — {escape(task["owner"])}</text>'
    )

parts.append("</svg>")

output = "gantt_chart.svg"
with open(output, "w", encoding="utf-8") as f:
    f.write("\n".join(parts))

print(f"✅ SVG сохранён: {output}")
print(f"   Холст: {canvas_w}×{canvas_h} px")
print(f"   Период: {START.strftime('%d.%m.%Y')} — {END.strftime('%d.%m.%Y')} ({total_days} дн.)")
