import asyncio
import inspect
from typing import Iterator, Coroutine, Awaitable, Generator, Iterable


async def old_coroutine():
    await asyncio.sleep(0)  # Имитация асинхронной операции
    return 1


async def new_coroutine():
    await asyncio.sleep(0)
    return 2


old_coro = old_coroutine()
new_coro = new_coroutine()

print("--- Old Coroutine ---")
print(f"isinstance(old_coro, Iterable): {isinstance(old_coro, Iterable)}")
print(f"isinstance(old_coro, Iterator): {isinstance(old_coro, Iterator)}")
print(f"isinstance(old_coro, Awaitable): {isinstance(old_coro, Awaitable)}")
print(f"isinstance(old_coro, Generator): {isinstance(old_coro, Generator)}")
print(f"isinstance(old_coro, Coroutine): {isinstance(old_coro, Coroutine)}")
print(f"asyncio.iscoroutine(old_coro): {asyncio.iscoroutine(old_coro)}")
print(f"inspect.iscoroutine(old_coro): {inspect.iscoroutine(old_coro)}")
print(f"inspect.isawaitable(old_coro): {inspect.isawaitable(old_coro)}")

print("\n--- New Coroutine ---")
print(f"isinstance(new_coro, Iterable): {isinstance(new_coro, Iterable)}")
print(f"isinstance(new_coro, Iterator): {isinstance(new_coro, Iterator)}")
print(f"isinstance(new_coro, Awaitable): {isinstance(new_coro, Awaitable)}")
print(f"isinstance(new_coro, Generator): {isinstance(new_coro, Generator)}")
print(f"isinstance(new_coro, Coroutine): {isinstance(new_coro, Coroutine)}")
print(f"asyncio.iscoroutine(new_coro): {asyncio.iscoroutine(new_coro)}")
print(f"inspect.iscoroutine(new_coro): {inspect.iscoroutine(new_coro)}")
print(f"inspect.isawaitable(new_coro): {inspect.isawaitable(new_coro)}")