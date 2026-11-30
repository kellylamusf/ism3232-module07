import database
from agent import SupportChatbot
from fake_model import FakeModel
from keyword_model import KeywordModel
from tools import NailSupplyTools


def make_bot(tmp_path, model):
    """Build a chatbot over a fresh database with the sample rows."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return SupportChatbot("Kem", "Be friendly.", NailSupplyTools(db_file), model)


def ask_for_tool(name, arguments):
    """Build the decision a model returns when it wants a tool."""
    return {"tool": name, "arguments": arguments}


def test_model_chosen_lookup_answers_from_the_database(tmp_path):
    model = FakeModel(
        [
            ask_for_tool("look_up_order", {"order_id": "S101"}),
            {"text": "Your order S101 has been ordered."},
        ]
    )
    bot = make_bot(tmp_path, model)
    bot.respond("Is order S101 in yet?")
    assert bot.history[1]["content"] == "Order S101 is ordered, pickup date 2026-11-24."


def test_made_up_date_never_reaches_the_database(tmp_path):
    model = FakeModel(
        [
            ask_for_tool(
                "request_pickup_change",
                {"order_id": "S101", "new_date": "2026-12-02"},
            ),
            {"text": "What date would you like?"},
        ]
    )
    bot = make_bot(tmp_path, model)
    bot.respond("Please change the pickup on order S101")
    assert database.waiting_requests(bot.tools.db_file) == []


def test_keyword_model_looks_up_an_order(tmp_path):
    bot = make_bot(tmp_path, KeywordModel())
    reply = bot.respond("Where is order S100?")
    assert reply == "Order S100 is arrived, pickup date 2026-11-20."
