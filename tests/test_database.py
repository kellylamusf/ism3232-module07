import database


def make_db(tmp_path):
    """Create a fresh database with the sample rows, in a folder only this test uses."""
    db_file = tmp_path / "test.db"
    database.create_tables(db_file)
    return db_file


def test_create_tables_twice_adds_no_duplicate_rows(tmp_path):
    db_file = make_db(tmp_path)
    database.create_tables(db_file)
    assert len(database.all_orders(db_file)) == 5
    assert len(database.product_names(db_file)) == 6


def test_find_order_needs_the_exact_id(tmp_path):
    db_file = make_db(tmp_path)
    assert database.find_order(db_file, "S100")["status"] == "arrived"
    assert database.find_order(db_file, "S1000") is None
    assert database.find_order(db_file, "s100") is None


def test_sql_in_an_order_id_is_just_text(tmp_path):
    db_file = make_db(tmp_path)
    assert database.find_order(db_file, "S100'; DROP TABLE special_orders;--") is None
    assert len(database.all_orders(db_file)) == 5


def test_change_requests_get_numbers_and_wait(tmp_path):
    db_file = make_db(tmp_path)
    first = database.add_change_request(db_file, "S100", "2026-12-02")
    second = database.add_change_request(db_file, "S101", "2026-12-03")
    assert (first, second) == (1, 2)
    assert len(database.waiting_requests(db_file)) == 2
    assert database.find_order(db_file, "S100")["pickup_date"] == "2026-11-20"


def test_approve_changes_the_pickup_date_once(tmp_path):
    db_file = make_db(tmp_path)
    database.add_change_request(db_file, "S100", "2026-12-02")
    assert database.approve_request(db_file, 1) == "Request 1 approved."
    assert database.find_order(db_file, "S100")["pickup_date"] == "2026-12-02"
    assert database.approve_request(db_file, 1) == "Request 1 is already approved."
    assert database.waiting_requests(db_file) == []


def test_reject_changes_nothing_and_cannot_be_approved_later(tmp_path):
    db_file = make_db(tmp_path)
    database.add_change_request(db_file, "S100", "2026-12-02")
    assert database.reject_request(db_file, 1) == "Request 1 rejected."
    assert database.approve_request(db_file, 1) == "Request 1 is already rejected."
    assert database.find_order(db_file, "S100")["pickup_date"] == "2026-11-20"

def test_status_report_counts_orders(tmp_path):
    db_file = make_db(tmp_path)
    report = database.status_report(db_file)
    assert report == [
        {"status": "arrived", "orders": 2},
        {"status": "ordered", "orders": 2},
        {"status": "picked up", "orders": 1},
    ]

def test_restock(tmp_path):
    db_file = make_db(tmp_path)
    database.restock(db_file, "UV lamp 48W", 15)
    assert database.find_product(db_file, "UV lamp 48W")["stock"] == 15

def test_restock_leaves_the_other_products_alone(tmp_path):
    db_file = make_db(tmp_path)
    database.restock(db_file, "UV lamp 48W", 15)
    assert database.find_product(db_file, "gel top coat")["stock"] == 30
    assert database.find_product(db_file, "clear acrylic powder")["stock"] == 0
