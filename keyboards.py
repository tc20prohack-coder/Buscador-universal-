from aiogram.utils.keyboard import ReplyKeyboardBuilder

def main_keyboard():
    kb = ReplyKeyboardBuilder()
    kb.button(text="🔎 Buscar")
    kb.button(text="🌐 Web")
    kb.button(text="🎬 Vídeos")
    kb.button(text="🖼 Imágenes")
    kb.button(text="🎵 Música")
    kb.button(text="ℹ️ Ayuda")
    kb.adjust(2, 2, 2)
    return kb.as_markup(resize_keyboard=True, input_field_placeholder="Escribe una búsqueda…")

def category_keyboard():
    return main_keyboard()
