import database
from tools import NailSupplyTools


def make_tools(tmp_path):
    """Build tools over a fresh database with the sample rows."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return NailSupplyTools(db_file)


def customer(text):
    """Build a history that holds one customer message."""
    return [{"role": "user", "content": text}]


def test_lookup_finds_the_id_inside_a_sentence(tmp_path):
    tools = make_tools(tmp_path)
    question = "Is my order S100 in yet?"
    reply = tools.run("look_up_order", {"order_id": question}, customer(question))
    assert reply == "Order S100 is arrived, pickup date 2026-11-20."


def test_made_up_order_id_is_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run("look_up_order", {"order_id": "S101"}, customer("Where is S100?"))
    assert "has not given that order ID" in reply


def test_a_typo_order_id_does_not_count_as_typed(tmp_path):
    tools = make_tools(tmp_path)
    history = customer("Move order S1000 to 2026-12-02")
    change = {"order_id": "S100", "new_date": "2026-12-02"}
    reply = tools.run("request_pickup_change", change, history)
    assert "has not given that order ID" in reply
    assert database.waiting_requests(tools.db_file) == []


def test_pickup_change_waits_for_staff(tmp_path):
    tools = make_tools(tmp_path)
    history = customer("Please move order S101 to 2026-12-02")
    change = {"order_id": "S101", "new_date": "2026-12-02"}
    reply = tools.run("request_pickup_change", change, history)
    assert "sent to staff" in reply
    assert len(database.waiting_requests(tools.db_file)) == 1
    assert database.find_order(tools.db_file, "S101")["pickup_date"] == "2026-11-24"


def test_made_up_date_is_refused(tmp_path):
    tools = make_tools(tmp_path)
    history = customer("Please move order S101")
    change = {"order_id": "S101", "new_date": "2026-12-02"}
    reply = tools.run("request_pickup_change", change, history)
    assert "has not given that date" in reply
    assert database.waiting_requests(tools.db_file) == []


def test_unknown_tool_is_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run("delete_everything", {}, customer("hi"))
    assert reply == "There is no tool named delete_everything."


def test_missing_value_is_refused(tmp_path):
    tools = make_tools(tmp_path)
    reply = tools.run("look_up_order", {}, customer("Where is my order?"))
    assert "order ID is missing" in reply


def test_check_product_gives_stock_and_price(tmp_path):
    tools = make_tools(tmp_path)
    question = "Do you have gel top coat in stock?"
    reply = tools.run("check_product", {"name": question}, customer(question))
    assert reply == "We have 30 of the gel top coat in stock, at $12.50."
