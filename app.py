import lime, types
import lime.widgets as widgets
from lime.util import *

@lime.register("splash", True)
def splash_register():
    return lime.create(
        "Kyomi",
        500,
        200,
        "center"
    )

@lime.init("splash")
def splash_window(win: lime.Window):
    button = widgets.Button("hello world!", 500)

    def click_button(_):
        print("hello world!")
        
    button.on_click(click_button)

    win.add_next(button)

