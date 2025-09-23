from manim import (BLACK, WHITE, ImageMobject, SVGMobject, Unwrite, Write,
                   config)
from manim_slides import Slide
from natsort import natsorted

from src.manim_presentation.utils import get_project_root

config.background_color = WHITE
light_theme_style = {
    "fill_color": BLACK,
    "background_stroke_color": WHITE,
}


class WKU(Slide):
    def __init__(self):
        super().__init__()
        self.people_image_dir = get_project_root() / "assets" / "people"
        self.wku_image_dir = get_project_root() / "assets" / "images"

    def construct(self):
        logo_svg = SVGMobject(
            str(self.wku_image_dir / "wku" / "wkucupboxline.svg")
        ).scale(2.0)
        self.play(Write(logo_svg))

        self.wait(1)
        self.next_slide()

        self.play(Unwrite(logo_svg))

        self.wait(1)
        self.next_slide()


if __name__ == "__main__":
    WKU().render()
