from capitalbot.bot import CapitalBot


def test_capitalbot_returns_helpful_fallback_answer():
    bot = CapitalBot(max_history=4)
    answer = bot.ask("Como eu devo me organizar no primeiro semestre?")
    assert isinstance(answer, str)
    assert len(answer) > 60
    normalized = answer.lower()
    assert any(word in normalized for word in ["calouro", "universidade", "estudo", "faculdade", "rotina"])