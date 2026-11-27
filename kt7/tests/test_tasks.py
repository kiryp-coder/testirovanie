import pytest

from tasks import (
    add_user,
    get_json,
    get_user,
    make_future_with_error,
    make_future_with_value,
    square_in_separate_thread,
)


@pytest.mark.asyncio
async def test_1_future_gets_expected_value(event_loop):
    future = make_future_with_value(event_loop, 42)

    result = await future

    assert result == 42


@pytest.mark.asyncio
async def test_2_future_gets_expected_error(event_loop):
    future = make_future_with_error(event_loop, ValueError("Неверные данные"))

    with pytest.raises(ValueError):
        await future


@pytest.mark.asyncio
async def test_3_http_request_returns_correct_answer(event_loop):
    data = await get_json("https://dog.ceo/api/breeds/image/random")

    assert data["status"] == "success"
    assert data["message"].startswith("https://images.dog.ceo/breeds/")


@pytest.mark.asyncio
async def test_4_database_adds_new_user(event_loop, tmp_path):
    db_file = tmp_path / "test.db"

    new_id = await add_user(db_file, "Ivan", "ivan@example.com")
    saved_user = await get_user(db_file, new_id)

    assert new_id == 1
    assert saved_user == (1, "Ivan", "ivan@example.com")


@pytest.mark.asyncio
async def test_5_function_in_separate_thread_returns_result(event_loop):
    result = await square_in_separate_thread(7)

    assert result == 49
