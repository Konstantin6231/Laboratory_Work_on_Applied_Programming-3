

from config import COLORS

def get_color(color_name):
    return COLORS.get(color_name, COLORS['primary'])

def get_colors():
    return COLORS.copy()