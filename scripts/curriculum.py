"""Optional one-page public résumé. Requires reportlab."""
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen import canvas

from content import CV, GITHUB, JAM, LINKEDIN, PROJECTS
from style import ROOT

path = ROOT / CV
path.parent.mkdir(exist_ok=True, parents=True)
pdf = canvas.Canvas(str(path), pagesize=A4, invariant=True)
pdf.setAuthor("Tales Paiva de Oliveira Filho")
pdf.setTitle("Tales Paiva | Desenvolvimento full stack")
W, H = A4
ink, body, accent, teal = "#191932", "#344053", "#503596", "#006968"


def write(y, text, size=11, color=body, bold=False, x=40, url=None):
    font = "Helvetica-Bold" if bold else "Helvetica"
    w = stringWidth(text, font, size)
    assert x+w <= W-35, text
    pdf.setFillColor(HexColor(color))
    pdf.setFont(font, size)
    pdf.drawString(x, H-y, text)
    if url:
        pdf.linkURL(url, (x,H-y-3,x+w,H-y+size), relative=0, thickness=0)


def section(y, title):
    write(y, title, 15, accent, True)
    pdf.setStrokeColor(HexColor("#d5d6e2"))
    pdf.line(40, H-y-7, W-40, H-y-7)


write(54, "Tales Paiva de Oliveira Filho", 27, ink, True)
write(79, "Desenvolvedor full stack   /   Engenharia da Computação", 14, accent, True)
write(101, "Pernambuco, Brasil", 11)
write(101, "github.com/talestfpn", 11, teal, True, 180, GITHUB)
write(101, "linkedin.com/in/tales-filho", 11, teal, True, 345, LINKEDIN)
section(140, "Formação e ensino")
write(169, "Engenharia da Computação | Escola Politécnica de Pernambuco, UPE", 12, ink, True)
write(188, "Graduação em andamento. Na monitoria de Programação Orientada a Objetos, ajudo alunos")
write(204, "do terceiro período a aplicar conceitos de orientação a objetos em exercícios de programação.")
section(241, "Experiência")
write(270, "MAGG IMOBI | Desenvolvimento full stack", 12, ink, True)
write(270, "Fifty Imobi", 11, teal, True, 480, PROJECTS[1][3])
write(289, "Desenvolvi e mantive painéis de gestão de imóveis com React, Next.js, Node.js e TypeScript.")
write(305, "Integrei formulários a APIs e trabalhei na validação de dados e no tratamento de erros.")
write(334, "CNTRL-R | Extensão universitária na POLI-UPE", 12, ink, True)
write(353, "Implementei mecânicas e sistemas de progressão em Godot com a equipe de jogos da POLI.")
write(369, "Na Global Game Jam 2026, participei do design e da programação de Molekula.", url=JAM)
section(407, "Pesquisa e projetos")
for y, i, tech, lines in [
    (437, 0, "React, TypeScript, ONNX Runtime Web", [
        "Investigo a detecção de equipamentos de proteção em obras pelo navegador do celular.",
        "A pesquisa dá continuidade a um estudo sobre detecção de EPIs aprovado no CONTECC."]),
    (504, 2, "Python, FastAPI, SPECTER, SVM", [
        "Projeto em equipe que classifica artigos a partir do resumo. A busca por similaridade usa",
        "a similaridade de cosseno para encontrar textos relacionados em um acervo de 1.500 artigos."]),
    (571, 3, "PostgreSQL, PGlite", [
        "Projeto de banco de dados em equipe. A interface executa SQL no navegador para demonstrar",
        "12 consultas e testar regras de integridade em um sistema de gestão de clínicas."]),
    (638, 4, "JavaScript, Node.js, Redis", [
        "Criei um laboratório para demonstrar filas, rankings e expiração de chaves em um seminário.",
        "O modo simulado permite repetir os exercícios sem instalar um servidor Redis."]),
]:
    write(y, PROJECTS[i][2], 12, teal, True, url=PROJECTS[i][3])
    write(y, tech, 10.5, body, x=196)
    for j, line in enumerate(lines):
        write(y+19+j*16, line)
section(711, "Tecnologias")
for i, (category, value) in enumerate([
    ("Linguagens", "TypeScript, JavaScript, Python, Java, C, C# e SQL"),
    ("Web e dados", "React, Next.js, Node.js, Express, FastAPI, PostgreSQL, MongoDB e Redis"),
    ("Testes e ferramentas", "pytest, HTTPX, Git, Docker e Godot"),
    ("Idiomas", "Português nativo e inglês intermediário com foco em leitura técnica"),
]):
    write(740+19*i, category, 10.5, ink, True)
    write(740+19*i, value, 10.5, x=170)
pdf.save()
