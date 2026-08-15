FRESHMAN_GUIDANCE = {
    "estudos": {
        "titulo": "Organização acadêmica",
        "conteudo": (
            "Para um calouro, o melhor começo é criar rotina de estudo e priorizar consistência. "
            "Defina horários fixos para estudar, use técnicas como Pomodoro, revise a matéria no mesmo dia "
            "e mantenha um planejamento semanal de tarefas."
        ),
    },
    "carreira": {
        "titulo": "Planejamento profissional",
        "conteudo": (
            "Comece a construir sua identidade profissional desde o início. Explore clubes, projetos, "
            "estágios, eventos e networking. A experiência prática vale muito mais do que só notas."
        ),
    },
    "financas": {
        "titulo": "Vida financeira universitária",
        "conteudo": (
            "Controle gastos com orçamento simples: renda, despesas fixas, lazer e reserva. Evite dívidas pequenas "
            "que se tornam recorrentes. Priorize investimento em conhecimento e saúde."
        ),
    },
    "bem_estar": {
        "titulo": "Saúde e bem-estar",
        "conteudo": (
            "A universidade exige muito, mas o corpo e a mente precisam de suporte. Dormir bem, exercitar-se, "
            "cuidar da alimentação e pedir ajuda quando necessário são atitudes inteligentes."
        ),
    },
    "social": {
        "titulo": "Vínculos e adaptação",
        "conteudo": (
            "Crie conexões com colegas, professores e monitores. Vínculos ajudam na adaptação acadêmica e emocional "
            "e podem evoluir para oportunidades de colaboração e aprendizado."
        ),
    },
}

TOPIC_SUGGESTIONS = [
    "Como me organizar no primeiro semestre?",
    "Qual é a melhor forma de estudar para provas?",
    "Como escolher uma área de carreira?",
    "Como controlar meu orçamento universitário?",
    "Como lidar com pressão e ansiedade na faculdade?",
]


def fallback_response(user_message: str) -> str:
    message = user_message.lower()

    if "estudar" in message or "prova" in message or "organizar" in message:
        return (
            "Como calouro, o melhor caminho é criar uma rotina simples e consistente. "
            "Reserve blocos fixos de estudo, revise o conteúdo no mesmo dia, use resumos, "
            "e inclua pausas curtas para manter foco. A disciplina vem mais da constância do que da pressão."
        )

    if "carreira" in message or "futuro" in message or "profissão" in message:
        return (
            "Para construir uma carreira com clareza, comece explorando áreas, participando de projetos, "
            "fazendo networking e buscando estágios. A faculdade não é só teoria: experiências práticas "
            "fazem diferença na sua trajetória."
        )

    if "dinheiro" in message or "orçamento" in message or "financeiro" in message:
        return (
            "Uma boa gestão financeira universitária começa por um controle simples dos gastos. "
            "Defina prioridades, mantenha um orçamento mensal, evite compras impulsivas e monte uma reserva "
            "para imprevistos. O controle financeiro reduz estresse e dá mais liberdade."
        )

    if "ansiedade" in message or "estresse" in message or "pressão" in message:
        return (
            "É normal sentir pressão na universidade. O ideal é reconhecer o problema, organizar melhor o tempo, "
            "descansar, pedir ajuda e não tentar fazer tudo ao mesmo tempo. A qualidade do estudo melhora "
            "quando você cuida da sua saúde mental."
        )

    return (
        "Como mentor do CapitalBot, eu te ajudaria a pensar com calma e estratégia. "
        "Na faculdade, o mais importante é construir uma rotina sustentável, buscar apoio dos professores, "
        "conhecer pessoas e investir em habilidades práticas. Você não precisa ter tudo resolvido de uma vez: "
        "o ideal é evoluir de forma consistente e inteligente."
    )