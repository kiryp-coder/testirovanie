import asyncio

import aiohttp
import aiosqlite


async def put_value_later(future, value):
    await asyncio.sleep(0.1)
    future.set_result(value)


async def put_error_later(future, error):
    await asyncio.sleep(0.1)
    future.set_exception(error)


def make_future_with_value(event_loop, value):
    future = event_loop.create_future()
    event_loop.create_task(put_value_later(future, value))
    return future


def make_future_with_error(event_loop, error):
    future = event_loop.create_future()
    event_loop.create_task(put_error_later(future, error))
    return future


async def get_json(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.json()
    return data


async def add_user(db_file, name, email):
    async with aiosqlite.connect(db_file) as db:
        await db.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT)")
        cursor = await db.execute("INSERT INTO users (name, email) VALUES (?, ?)", (name, email))
        await db.commit()
        new_id = cursor.lastrowid
    return new_id


async def get_user(db_file, user_id):
    async with aiosqlite.connect(db_file) as db:
        cursor = await db.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
        user = await cursor.fetchone()
    return user


async def slow_square(number):
    await asyncio.sleep(0.1)
    return number * number


def run_slow_square(number):
    return asyncio.run(slow_square(number))


async def square_in_separate_thread(number):
    result = await asyncio.to_thread(run_slow_square, number)
    return result
