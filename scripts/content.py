GITHUB = "https://github.com/talestfpn"
LINKEDIN = "https://www.linkedin.com/in/tales-filho/"
CV = "output/pdf/tales-paiva.pdf"
REDIS = "https://prototipo-redis-seminario.vercel.app/"
JAM = "https://globalgamejam.org/users/talestfpn"

# Slug, área, nome, destino, ação, descrição, tecnologias
PROJECTS = [
    ("epi", "Visão computacional", "EPI Edge Guard", GITHUB + "/epi-edge-guard", "Código",
     "Investigo como detectar capacetes e coletes no próprio celular, sem enviar imagens da obra a um servidor.",
     ["TypeScript", "ONNX", "YOLO"]),
    ("fifty", "Desenvolvimento web", "Fifty Imobi", "https://www.fiftyimobi.com/", "Site",
     "Desenvolvi painéis para a equipe da imobiliária cadastrar imóveis e acompanhar o estoque disponível.",
     ["Next.js", "Node.js", "TypeScript"]),
    ("arxiv", "Machine learning", "arXiv Classifier", GITHUB + "/projeto_ia", "Código",
     "Cole o resumo de um artigo para descobrir sua categoria e encontrar trabalhos semelhantes em uma base de 1.500 artigos.",
     ["Python", "FastAPI", "SPECTER"]),
    ("med", "Banco de dados", "MedControl", "https://medcontrol-equipe07.vercel.app/", "Demo",
     "Explore o banco de uma clínica fictícia. Rode 12 consultas e teste o que acontece quando uma regra de integridade falha.",
     ["PostgreSQL", "PGlite", "SQL"]),
    ("redis", "Sistemas de dados", "Redis Lab", REDIS, "Demo",
     "Experimente uma fila, monte um ranking e veja uma chave expirar. Criei o laboratório para um seminário da POLI.",
     ["JavaScript", "Node.js", "Redis"]),
    ("game", "Game Jam Plus", "Proletariado Simulator", GITHUB + "/Proletariado-Simulator", "Código",
     "Um jogo de sátira política em que Zé do Corre começa fazendo bicos e pode chegar à Presidência.",
     ["Godot", "C#", ".NET"]),
]

BUILDING = [
    ("lab", "EPI Edge Guard", "Testes no celular", GITHUB + "/epi-edge-guard", "Pesquisa",
     "Quero medir quanto tempo três versões do YOLO levam para analisar a mesma cena em celulares diferentes.",
     ["YOLOv8n", "YOLOv10n", "YOLO11n"]),
    ("alerts", "EPI Edge Guard", "Alertas de segurança", GITHUB + "/epi-edge-guard", "Pesquisa",
     "Se o capacete some por um instante atrás de uma coluna, quando o app deve avisar? Estou estudando esse intervalo.",
     ["Visão computacional", "PWA"]),
]

STACK = [
    ("Linguagens", "TypeScript Python JavaScript Java C C# SQL"),
    ("Web", "React Next.js Node.js FastAPI Express Tailwind"),
    ("Dados e IA", "PostgreSQL Redis MongoDB SPECTER YOLO ONNX"),
    ("Ferramentas", "Git GitHub Docker pytest Godot Vercel"),
]
