"""Сервис генерации аватарок для пользователей."""

import random
from io import BytesIO

from django.core.files.base import ContentFile
from PIL import Image, ImageDraw, ImageFont


COLOR_LIGHT_PURPLE = (232, 222, 248)
COLOR_LIGHT_BLUE = (217, 236, 242)
COLOR_LIGHT_GREEN = (228, 240, 217)
COLOR_LIGHT_PEACH = (247, 226, 217)
COLOR_LIGHT_ORANGE = (248, 232, 217)
COLOR_LIGHT_SKY = (217, 232, 248)
COLOR_LIGHT_PINK = (242, 217, 236)
COLOR_LIGHT_MINT = (217, 242, 235)

BACKGROUND_COLORS = [
    COLOR_LIGHT_PURPLE,
    COLOR_LIGHT_BLUE,
    COLOR_LIGHT_GREEN,
    COLOR_LIGHT_PEACH,
    COLOR_LIGHT_ORANGE,
    COLOR_LIGHT_SKY,
    COLOR_LIGHT_PINK,
    COLOR_LIGHT_MINT,
]

AVATAR_SIZE = 200
AVATAR_WIDTH, AVATAR_HEIGHT = AVATAR_SIZE, AVATAR_SIZE

FONT_SIZE_LARGE = 150
FONT_SIZE_FALLBACK = 80

TEXT_COLOR = (60, 60, 60)

IMAGE_FORMAT = 'PNG'

FONT_PATH_MACOS = '/System/Library/Fonts/Helvetica.ttc'
FONT_PATH_LINUX = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'


def generate_avatar_for_user(user):
    """
    Генерирует аватарку с первой буквой имени пользователя.
    Возвращает ContentFile для сохранения в ImageField.
    """
    first_letter = user.name[0].upper() if user.name else '?'
    bg_color = random.choice(BACKGROUND_COLORS)

    image = Image.new('RGB', (AVATAR_WIDTH, AVATAR_HEIGHT), bg_color)
    draw = ImageDraw.Draw(image)

    try:
        font = ImageFont.truetype(FONT_PATH_MACOS, FONT_SIZE_LARGE)
    except (OSError, IOError):
        try:
            font = ImageFont.truetype(FONT_PATH_LINUX, FONT_SIZE_LARGE)
        except (OSError, IOError):
            font = ImageFont.load_default(size=FONT_SIZE_FALLBACK)

    bbox = draw.textbbox((0, 0), first_letter, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = (AVATAR_WIDTH - text_width) / 2 - bbox[0]
    y = (AVATAR_HEIGHT - text_height) / 2 - bbox[1]

    draw.text((x, y), first_letter, fill=TEXT_COLOR, font=font)

    img_io = BytesIO()
    image.save(img_io, format=IMAGE_FORMAT)

    return ContentFile(img_io.getvalue())
