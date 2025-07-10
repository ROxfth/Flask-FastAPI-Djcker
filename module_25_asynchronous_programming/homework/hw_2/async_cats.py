import asyncio
import aiohttp
from pathlib import Path
from typing import Coroutine, Any
from aiohttp import ClientPayloadError
from config import URL, OUT_PATH


async def get_cat(client: aiohttp.ClientSession, idx: int) -> None:
    """
    Асинхронно загружает изображение кота с указанным индексом.
    :param client: aiohttp.ClientSession - сессия HTTP-клиента для выполнения запроса.
    :param idx: int - индекс изображения кота для сохранения.
    :return: - None
    """
    try:
        async with client.get(URL) as response:
            print(response.status)
            result: bytes = await response.read()
            await write_to_disk(result, idx)
    except (aiohttp.ClientError, ClientPayloadError) as e:
        print(f'[Async] Ошибка {idx}: {e}')


def write_to_file(content: bytes, idx: int) -> None:
    """
    Синхронно записывает содержимое в файл на диск.
    :param content: bytes - байтовое содержимое для записи.
    :param idx: int - идентификатор файла для формирования имени.
    :return: - None
    """
    file_path: Path = OUT_PATH / f'{idx}.png'
    with open(file_path, mode='wb') as f:
        f.write(content)


async def write_to_disk(content: bytes, idx: int) -> None:
    """
    Асинхронно планирует запись содержимого на диск.
    :param content: bytes - байтовое содержимое для записи.
    :param idx: int - идентификатор файла для формирования имени.
    :return: - None
    """
    loop: asyncio.AbstractEventLoop = asyncio.get_running_loop()
    await loop.run_in_executor(None, write_to_file, content, idx)


async def get_all_cats(num_cats: int):
    """
    Асинхронно загружает указанное количество изображений котов.
    :param num_cats: int - количество изображений котов для загрузки.
    :return: - None
    """
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        tasks: list[Coroutine[Any, Any, None]] = [get_cat(client, i) for i in range(num_cats)]
        return await asyncio.gather(*tasks)


def main(num_cats: int):
    """
    Запуск асинхронной загрузки котов.
    :param num_cats: int - количество изображений котов для загрузки.
    :return: - None
    """
    asyncio.run(get_all_cats(num_cats))
