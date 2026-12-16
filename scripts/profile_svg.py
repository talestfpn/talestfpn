"""Render the profile. Python 3.12+, standard library only."""
from html import escape
from textwrap import wrap

from activity import snapshot
from content import BUILDING, CV, GITHUB, JAM, LINKEDIN, PROJECTS, STACK
from style import (CYAN, GOLD, GREEN, INK, LINE, PANEL, ROOT, SOFT, VIOLET,
                   WHITE, label, rect, save, tags)


def header():
    body = """<defs>
<radialGradient id="violet" cx=".16" cy=".05" r=".64"><stop stop-color="#2c1c50"/><stop offset="1" stop-color="#100b23" stop-opacity="0"/></radialGradient>
<radialGradient id="teal" cx=".87" cy="1" r=".56"><stop stop-color="#0e313e"/><stop offset="1" stop-color="#0a1c23" stop-opacity="0"/></radialGradient>
<linearGradient id="name"><stop stop-color="#ffffff"/><stop offset="1" stop-color="#b79aff"/></linearGradient>
<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="9" cy="9" r="1" fill="#bbb2fc" opacity=".14"/></pattern>
<style>
.code{animation:write .55s both}
@keyframes write{from{opacity:.58;transform:translateY(4px)}to{opacity:1;transform:translateY(0)}}
</style></defs>"""
    for fill in ["violet", "teal", "dots"]:
        body += rect(1, 1, 878, 268, f"url(#{fill})", 14)
    body += '<circle cx="44" cy="39" r="4" fill="#48e599"/>'
    body += label(57, 44, "~/talestfpn  ·  Recife, PE", 14, SOFT, 400, True)
    body += label(39, 113, "Tales Paiva", 65, "url(#name)", 800)
    body += '<g class="cursor">' + rect(407, 65, 9, 50, VIOLET) + '</g>'
    body += label(43, 154, "Engenharia da Computação • POLI-UPE", 19, WHITE, 600)
    body += label(43, 198, "❯", 19, GREEN, 700, True) + label(66, 198, "Desenvolvedor full stack", 18, CYAN, 600, True)
    body += label(43, 234, "Web  /  IA aplicada  /  Jogos", 15, SOFT, 400, True)
    body += rect(483, 36, 360, 198, PANEL, 12, LINE)
    body += rect(484, 37, 358, 31, "#191c2b", 11) + rect(484, 55, 358, 13, "#191c2b")
    for i, color in enumerate(["#fd6b68", GOLD, GREEN]):
        body += f'<circle cx="{501+i*14}" cy="52" r="4" fill="{color}"/>'
    body += label(663, 57, "tales.ts", 13, SOFT, 400, True, "middle")
    for i, (code, color) in enumerate([("const tales = {", VIOLET), ('  web: "React + Node.js",', CYAN),
                                       ('  pesquisa: "Visão computacional",', GREEN),
                                       ('  ensino: "POO",', GOLD), ('  jogos: "Godot + C#"', CYAN), ("};", VIOLET)]):
        y = 94 + i * 24
        body += label(502, y, i+1, 13, "#7e88a3", 400, True)
        body += f'<g class="code" style="animation-delay:{.24*i}s" xml:space="preserve">'
        body += label(526, y, code, 14, color, 500, True) + "</g>"
    return save("header", "Tales Paiva • Desenvolvimento full stack, IA aplicada e jogos • POLI-UPE", body, 270, bg=INK)


def section(n, command, title):
    body = rect(1, 12, 5, 28, VIOLET, 2)
    body += label(22, 33, f"{n:02}", 16, VIOLET, 700, True)
    body += label(61, 33, "tales@github", 16, GREEN, 600, True)
    body += label(178, 33, ":~$", 16, CYAN, 500, True)
    body += label(220, 33, command, 16, WHITE, 600, True)
    body += '<g class="cursor">' + rect(228+len(command)*9.65, 18, 9, 18, VIOLET) + "</g>"
    body += label(856, 33, title.upper(), 15, SOFT, 600, True, "end")
    save(f"title-{n}", title, body, 52)
    return image(f"title-{n}", title)


def about():
    lines = [
        "Estudo Engenharia da Computação na POLI-UPE e sou monitor de orientação a objetos.",
        "No trabalho, desenvolvo sistemas para imobiliárias. Na pesquisa, quero descobrir se",
        "um celular consegue identificar a falta de um capacete sem enviar o vídeo para a nuvem.",
    ]
    body = "".join(label(31, 44+i*30, line, 19) for i, line in enumerate(lines))
    body += rect(30, 129, 820, 1, LINE)
    for i, (title, detail, color) in enumerate([
        ("Web", "Painéis e APIs", CYAN), ("Pesquisa", "IA no dispositivo", VIOLET),
        ("Extensão", "Jogos na CNTRL-R", GREEN)]):
        x = 33 + 280*i
        body += label(x, 164, title, 15, color, 600, True) + label(x, 193, detail, 20, WHITE, 600)
    return save("about", " ".join(lines), body, 222)


def milestones():
    items = [
        ("POLI-UPE", "Monitoria", "Programação orientada a objetos com turmas do 3º período.", CYAN),
        ("CONTECC", "Pesquisa aprovada", "Estudo sobre detecção de EPIs em obras de Jaboatão dos Guararapes.", GOLD),
        ("Global Game Jam 2026", "Molekula", "Participei do design e da programação de um jogo em que máscaras dão poderes.", VIOLET),
    ]
    body = ""
    for i, (org, title, text, color) in enumerate(items):
        x = 295*i + 1
        body += rect(x, 1, 288, 193, PANEL, 12, LINE) + rect(x+10, 1, 268, 4, color, 2)
        body += label(x+20, 39, org, 15, color, 600, True) + label(x+20, 74, title, 23, WHITE, 700)
        for j, line in enumerate(wrap(text, 28)):
            body += label(x+20, 106+22*j, line, 17, SOFT)
    return save("milestones", " ".join(f"{a} • {b}. {c}" for a,b,c,_ in items), body, 195, bg=None)


def card(entry, color):
    slug, area, name, url, action, text, stack = entry
    body = f"""<defs><linearGradient id="shade" x2="1" y2="1">
<stop stop-color="{color}" stop-opacity=".14"/><stop offset="1" stop-color="{color}" stop-opacity="0"/>
</linearGradient></defs>"""
    body += rect(1, 1, 438, 244, "url(#shade)", 14)
    body += label(22, 35, area.upper(), 14, color, 700, True)
    body += label(418, 35, action + " ↗", 14, GREEN, 600, True, "end")
    body += label(21, 76, name, 28, WHITE, 700)
    for i, line in enumerate(wrap(text, 42)):
        body += label(22, 108+i*23, line, 18, "#dae0f3")
    body += tags(stack, 22, 198, color)
    alt = save(slug, f"{name} • {text} ({', '.join(stack)})", body, 246, 440)
    return f'<a href="{url}">{image(slug, alt, "348")}</a>'


def image(slug, alt, width="100%"):
    return f'<img src="profile/{slug}.svg" width="{width}" alt="{escape(alt, quote=True)}" />'


def center(*items):
    return '<p align="center">\n' + '\n'.join(items) + '\n</p>'


def buttons():
    output = []
    for name, title, href, width in [("linkedin", "LinkedIn", LINKEDIN, 116),
                                    ("cv", "Baixar resumo", CV, 157),
                                    ("repo", "EPI Edge Guard", PROJECTS[0][3], 171)]:
        accent = name == "cv"
        body = label(width/2, 24, title, 15, INK if accent else WHITE, 700, True, "middle")
        save(name, title, body, 38, width, VIOLET if accent else PANEL)
        output.append(f'<a href="{href}">{image(name, title, str(width))}</a>')
    return center(*output)


def footer():
    body = label(433, 34, "✓ build passed  ·  obrigado pela visita", 16, CYAN, 600, True, "middle")
    body += '<g class="cursor">' + rect(630, 20, 8, 17, VIOLET) + '</g>'
    body += """<defs><linearGradient id="wave"><stop stop-color="#452580"/><stop offset="1" stop-color="#117486"/></linearGradient></defs>
<path fill="url(#wave)" opacity=".35" d="M0 62C183 26 276 102 492 61S780 40 880 58V120H0Z"/>
<path fill="url(#wave)" d="M0 86C170 57 322 111 531 81S776 68 880 84V120H0Z"/>"""
    return save("footer", "Obrigado pela visita!", body, 120, bg=None)


def main():
    from charts import heatmaps, languages, stats
    count, stars, langs, days, private = snapshot()
    flat, iso = heatmaps(days)
    colors = [VIOLET, CYAN, CYAN, VIOLET, VIOLET, CYAN]
    blocks = [
        "<!-- Gerado por scripts/profile_svg.py. Edite os dados em scripts/content.py. -->",
        image("header", header()), buttons(),
        section(1, "whoami", "Sobre"), image("about", about()),
        section(2, "git log --oneline", "Conquistas"), image("milestones", milestones()),
        center(f'<a href="{JAM}">Molekula na Global Game Jam</a>'),
        section(3, "ls projetos/", "Projetos em destaque"),
        center(*(card(p, c) for p,c in zip(PROJECTS, colors))),
        center(f'<a href="{GITHUB}/Prot-tipo-Redis">Código do Redis Lab</a> · '
               f'<a href="{GITHUB}/rpg-lpoo">RPG em Java</a> · '
               f'<a href="{GITHUB}/projeto-biblioteca-c">Biblioteca em C</a>'),
        section(4, "git status", "Em construção"),
        center(*(card(p, c) for p,c in zip(BUILDING, [GOLD, GREEN]))),
        section(5, "cat stack.txt", "Tecnologias"),
        center('<img src="https://skillicons.dev/icons?i=ts,py,js,java,c,cs,react,nextjs,nodejs,fastapi,express,tailwind,postgres,redis,mongodb,git,github,docker,godot,vercel&amp;theme=dark&amp;perline=10" width="600" alt="Tecnologias dos projetos abaixo" />'),
        *[f"◆ **{area}**<br>\n" + " ".join(f"<kbd>{t}</kbd>" for t in tech.split()) for area,tech in STACK],
        section(6, "git shortlog", "Atividade"),
        image("stats", stats(count, stars, days, private)), image("langs", languages(langs)),
        image("heatmap", flat), image("heatmap-3d", iso),
        section(7, "ping tales", "Contato"),
        center("<em>Aberto a estágios e projetos de desenvolvimento web e IA aplicada.</em>"),
        center(f'<a href="{LINKEDIN}">LinkedIn</a> · <a href="{CV}">Resumo profissional (PDF)</a> · '
               f'<a href="{GITHUB}?tab=repositories">Repositórios</a>'),
        image("footer", footer()),
    ]
    (ROOT / "README.md").write_text("\n\n".join(blocks)+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
