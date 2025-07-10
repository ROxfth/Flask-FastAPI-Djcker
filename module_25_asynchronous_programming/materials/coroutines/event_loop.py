import asyncio


@asyncio.coroutine
def coroutine_loop():
    print('Starting coroutine_loop')
    yield from asyncio.sleep(1)

