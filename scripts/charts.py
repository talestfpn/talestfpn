from style import CYAN, GOLD, GREEN, LINE, SOFT, VIOLET, WHITE, label, rect, save

LEVELS = ["#212639", "#453379", "#7050bb", "#9873ef", "#cbb5ff"]
MONTHS = "jan fev mar abr mai jun jul ago set out nov dez".split()


def stats(count, stars, days, private):
    total = sum(n for _, n in days)
    active = sum(n > 0 for _, n in days)
    best = run = 0
    for _, n in days:
        run = run + 1 if n else 0
        best = max(best, run)
    scope = "Inclui dados privados" if private else "Dados públicos"
    body = label(24, 34, "GITHUB", 15, VIOLET, 600, True)
    body += label(856, 34, scope + days[-1][0].strftime("  •  %d/%m/%Y"), 15, SOFT, 400, True, "end")
    values = [(count, "repositórios"), (stars, "estrelas"), (total, "contribuições"),
              (active, "dias ativos"), (best, "dias seguidos")]
    for i, (value, title) in enumerate(values):
        x = 89+175*i
        body += label(x, 89, value, 35, WHITE, 700, False, "middle")
        body += label(x, 116, title, 17, SOFT, 400, False, "middle")
        if i:
            body += rect(x-87, 56, 1, 62, LINE)
    body += label(440, 153, "Contribuições e maior sequência nos últimos 365 dias", 15, CYAN, 400, True, "middle")
    return save("stats", scope + ". " + ", ".join(f"{n} {t}" for n,t in values), body, 175)


def languages(counts):
    items = counts.most_common(5)
    rest = sum(counts.values()) - sum(n for _,n in items)
    if rest:
        items.append(("Outras", rest))
    body = label(24, 33, "LINGUAGENS", 15, VIOLET, 700, True)
    body += label(854, 33, "Por volume de código • sem forks", 15, SOFT, 400, True, "end")
    x = 24
    alt = []
    for i, ((name, n), color) in enumerate(zip(items, [VIOLET, CYAN, "#5a92fe", GOLD, GREEN, "#98a2bb"])):
        f = n / sum(counts.values())
        body += rect(round(x), 54, round(x+832*f)-round(x), 12, color)
        x += 832*f
        tx, ty = 26+(i%3)*283, 102+(i//3)*32
        pct = f"{f:.1%}".replace(".", ",")
        alt.append(f"{name} {pct}")
        body += rect(tx, ty-11, 11, 11, color, 5)
        body += label(tx+19, ty, name, 17, WHITE, 600)
        body += label(tx+252, ty, pct, 15, SOFT, 400, True, "end")
    return save("langs", ", ".join(alt), body, 160)


def heatmaps(days):
    offset = (days[0][0].weekday()+1) % 7
    peak = max(n for _,n in days)
    top = sum(n for _,n in days)
    heading = f"{top} contribuições em 365 dias"
    flat = label(24, 34, "CONTRIBUIÇÕES", 15, VIOLET, 700, True)
    flat += label(854, 34, heading, 15, SOFT, 400, True, "end")
    iso = label(24, 34, "CONTRIBUIÇÕES EM 3D", 15, CYAN, 700, True)
    iso += label(854, 34, f"Pico diário • {peak}", 15, SOFT, 400, True, "end")
    for j, name in [(1, "seg"), (3, "qua"), (5, "sex")]:
        flat += label(18, 88+j*15, name, 13, SOFT, 400, True)
    last_month = -5
    for i, (day, value) in enumerate(days):
        week, row = divmod(offset+i, 7)
        level = 0 if not value else 1 + int(3*(value/peak)**.6)
        color = LEVELS[level]
        if (not i or day.day == 1) and week-last_month >= 2 and week < 52:
            month = MONTHS[day.month-1]
            flat += label(57+15*week, 64, month, 14, SOFT, 400, True)
            iso += label(20+14*week, 198+week*1.65, month, 13, SOFT, 400, True)
            last_month = week
        flat += rect(57+15*week, 77+15*row, 12, 12, color, 3)
        x, y = 129 + 14*week - 15*row, round(106 + 1.65*week + 9*row, 2)
        h = round(77*(value/peak)**.65) if value else 0
        iso += f'<g transform="translate({x} {y})">'
        if h:
            iso += f'<path fill="#6645b3" d="M-13 8v-{h}l12 1.5v{h}z"/>'
            iso += f'<path fill="#49317f" d="M-1 9.5v-{h}l13 -8v{h}z"/>'
        iso += f'<path fill="{color}" d="M0 -{h}l12 1.5 -13 8 -12 -1.5z"/></g>'
    for j, color in enumerate(LEVELS):
        flat += rect(717+15*j, 199, 12, 12, color, 3)
    flat += label(666, 210, "menos", 14, SOFT, 400, True) + label(798, 210, "mais", 14, SOFT, 400, True)
    return (save("heatmap", heading, flat, 230),
            save("heatmap-3d", f"{heading}. A altura indica o total diário, com pico de {peak}.", iso, 315))
