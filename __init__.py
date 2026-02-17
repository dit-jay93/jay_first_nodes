# custom_nodes/jay_first_nodes/__init__.py

from .jay_grain import JayFilmGrain

NODE_CLASS_MAPPINGS = {
    "JayFilmGrain": JayFilmGrain
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "JayFilmGrain": "Jay Film Grain (First Node)"
}
