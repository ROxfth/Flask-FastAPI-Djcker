"""
Здесь происходит логика обработки изображения
"""
import os
from typing import Optional
from PIL import Image, ImageFilter


def blur_image(src_path: str, dst_path: Optional[str] = None) -> str:
    """
    Функция принимает на вход имя входного и выходного файлов.
    Применяет размытие по Гауссу со значением 5.

    :param src_path: str - имя входного файла
    :param dst_path: str - имя выходного файла
    :return: str - имя выходного файла
    """
    if dst_path is None:
        dst_path = os.path.join(
            os.path.dirname(src_path),
            f'blur_{os.path.basename(src_path)}'
        )

    with Image.open(src_path) as img:
        img.load()
        new_img = img.filter(ImageFilter.GaussianBlur(5))
        new_img.save(dst_path)

    return dst_path
