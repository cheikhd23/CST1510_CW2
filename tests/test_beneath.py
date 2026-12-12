from contextlib import closing
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from app_model import db
from app_model.records import count_records, load_csv, search_records
from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user

PROJECT = Path(__file__).resolve().parents[1]
DEMO_PASSWORD = "demo-test-only"


@pytest.fixture
def connect_test_database(tmp_path, monkeypatch):
    def connect():
        return original_connect(tmp_path / "test.db")

    original_connect = db.connect_database
    monkeypatch.setattr(db, "connect_database", connect)
    with closing(connect()) as conn:
        create_user_table(conn)
        load_csv(conn, PROJECT / "DATA" / "raw.csv")
    return connect


def open_page(page, logged_in=False):
    app = AppTest.from_file(str(PROJECT / "main.py"))
    app.session_state["logged_in"] = logged_in
    app.session_state["username"] = "demo-user" if logged_in else ""
    app.session_state["role"] = "user" if logged_in else ""
    app.switch_page(f"pages/{page}").run()
    assert not app.exception
    return app


def click_button(app, label):
    next(button for button in app.button if button.label == label).click().run()
    assert not app.exception


def test_registration_stores_a_hash_and_allows_login(connect_test_database):
    with closing(connect_test_database()) as conn:
        assert register_user(conn, "demo-user", DEMO_PASSWORD)[0]
        assert get_user(conn, "demo-user")[2] != DEMO_PASSWORD
        assert login_user(conn, "demo-user", DEMO_PASSWORD)[0]


def test_registration_rejects_short_password(connect_test_database):
    with closing(connect_test_database()) as conn:
        assert not register_user(conn, "demo-user", "short")[0]
        assert get_user(conn, "demo-user") is None


def test_registration_rejects_duplicate_username(connect_test_database):
    with closing(connect_test_database()) as conn:
        assert register_user(conn, "demo-user", DEMO_PASSWORD)[0]
        assert not register_user(conn, "DEMO-USER", "another-password")[0]
        assert login_user(conn, "demo-user", DEMO_PASSWORD)[0]


def test_login_rejects_wrong_password(connect_test_database):
    with closing(connect_test_database()) as conn:
        assert register_user(conn, "demo-user", DEMO_PASSWORD)[0]
        assert not login_user(conn, "demo-user", "wrong-password")[0]


@pytest.mark.parametrize("page", ["1_Data.py", "2_Dashboard.py", "3_Manage.py"])
def test_pages_require_login(connect_test_database, page):
    app = open_page(page)
    assert "Please log in" in app.warning[0].value


def test_search_for_missing_place_shows_empty_table(connect_test_database):
    app = open_page("1_Data.py", logged_in=True)
    app.text_input[0].set_value("missing-test-place-2047").run()
    assert not app.exception
    assert app.dataframe[0].value.empty
    assert "No matches" in app.info[0].value


def test_dashboard_handles_empty_group_selection(connect_test_database):
    app = open_page("2_Dashboard.py", logged_in=True)
    assert any(metric.label == "Deepest earthquake" for metric in app.metric)
    app.sidebar.multiselect[0].set_value([]).run()
    assert not app.exception
    assert "No earthquakes match" in app.warning[0].value


def test_manage_add_edit_delete(connect_test_database):
    app = open_page("3_Manage.py", logged_in=True)
    place = "Temporary earthquake test, Alaska"
    with closing(connect_test_database()) as conn:
        initial_count = count_records(conn)
        assert search_records(conn, "place", place).empty

    app.text_input(key="add_time").set_value("2026-11-18 12:30:00")
    app.text_input(key="add_place").set_value(place)
    app.number_input(key="add_mag").set_value(3.4)
    app.number_input(key="add_depth_km").set_value(12.5)
    click_button(app, "Add record")

    with closing(connect_test_database()) as conn:
        rows = search_records(conn, "place", place)
        assert len(rows) == 1
        row_id = int(rows.iloc[0]["row_id"])
        assert rows.iloc[0]["depth_km"] == 12.5

    app.number_input(key="edit_id").set_value(row_id)
    next(widget for widget in app.selectbox if widget.label == "Column to change").select(
        "depth_km"
    ).run()
    app.number_input(key="edit_depth_km").set_value(15.0)
    click_button(app, "Save change")

    with closing(connect_test_database()) as conn:
        assert search_records(conn, "place", place).iloc[0]["depth_km"] == 15.0

    assert next(button for button in app.button if button.label == "Delete record").disabled
    app.number_input(key="delete_id").set_value(row_id)
    app.checkbox[0].check().run()
    click_button(app, "Delete record")

    with closing(connect_test_database()) as conn:
        assert search_records(conn, "place", place).empty
        assert count_records(conn) == initial_count
