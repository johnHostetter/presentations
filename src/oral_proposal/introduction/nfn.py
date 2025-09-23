from manim import *
from manim_beamer.bibtex import BibTexManager, CitedTex
from manim_beamer.blocks import AlertBlock, ExampleBlock
from manim_beamer.lists import AdvantagesList, DisadvantagesList, ItemizedList
from manim_beamer.slides import SlideWithBlocks

from src.manim_presentation.utils import get_project_root

config.background_color = WHITE
light_theme_style = {
    "fill_color": BLACK,
    "background_stroke_color": WHITE,
}


def pros_and_cons() -> SlideWithBlocks:
    """
    Create a slide with two blocks: one for the advantages and one for the disadvantages of
    deep neural networks (DNNs).

    Returns:
        The slide with the two blocks.
    """
    bib = BibTexManager(path=get_project_root() / "oral_proposal" / "ref.bib")
    example_block = ExampleBlock(
        title="Advantages",
        content=AdvantagesList(
            items=[
                VGroup(Tex(r"\textbf{Powerful}", color=BLACK, font_size=42)),
                ItemizedList(
                    items=[
                        VGroup(
                            CitedTex(
                                "\\justifying {Same theoretical guarantees as DNNs ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "wang_mendel_universal_function_approx",  # 1992
                                    "wang_universal_function_approx",  # 1992
                                    "kosko_universal_function_approx",  # 1994
                                    "ying_necessary_1994",  # SISO FIS
                                    "zeng_approximation_1995",  # MIMO FIS
                                    "figueiredo_design_1999",  # NFNs
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                    ]
                ),
                VGroup(
                    Tex(r"\textbf{Transparent}", color=BLACK, font_size=42),
                ),
                ItemizedList(
                    items=[
                        VGroup(
                            # Tex(
                            #     "Historically designed by human experts (i.e., ``expert-designed'')",
                            #     color=BLACK,
                            # ),
                            CitedTex(
                                "\\justifying {Linguistic IF-THEN rules ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "lee_supervised_1992",
                                    "elkan_paradoxical_1994",
                                    "buckley_neural_1995",
                                    "chen_fuzzy_1995",
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                    ]
                ),
                VGroup(
                    Tex(r"\textbf{Sample efficient}", color=BLACK, font_size=42),
                ),
                ItemizedList(
                    items=[
                        VGroup(
                            # bib.slide_short_cite("berenji_learning_1992"),
                            CitedTex(
                                "\\justifying {A priori knowledge as linguistic rules ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "berenji_learning_1992",
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                    ]
                ),
            ]
        ),
    )
    alert_block = AlertBlock(
        title="Challenges",
        content=DisadvantagesList(
            items=[
                VGroup(
                    CitedTex(
                        "\\justifying {Human labor ",
                        bib.slide_short_cite_after_join_with_brackets(
                            "lee_flc_12", "klir_yuan"
                        ),
                        "}",
                        color=BLACK,
                        font_size=36,
                    ),
                ),
                # "Difficult & expensive to design",
                # bib.slide_short_cite("lee_flc_12"),
                # ItemizedList(
                #     items=[
                #         "Subconscious decision-making hard to articulate",
                #         "Requires domain expertise",
                #         "Time-consuming",
                #     ]
                # ),
                VGroup(
                    CitedTex(
                        "\\justifying {Complex mechanisms used to add new knowledge ",
                        bib.slide_short_cite_after_join_with_brackets(
                            "chen_self-organizing_1993",
                            "zhou_pseudo_1996",
                            "er_online_2004",
                        ),
                        "}",
                        color=BLACK,
                        font_size=36,
                    ),
                ),
                # "Unable to readily adapt to changes (e.g., add new knowledge)",
                # bib.slide_short_cite("klir_yuan"),
                # ItemizedList(
                #     items=[
                #         "Self-organizing NFNs may achieve this but with restrictions",
                #         bib.slide_short_cite("chen_self-organizing_1993"),
                #         bib.slide_short_cite("zhou_pseudo_1996"),
                #         bib.slide_short_cite("er_online_2004"),
                #     ]
                # ),
                VGroup(
                    CitedTex(
                        "\\justifying {Data-driven methods often specific to a certain task ",
                        bib.slide_short_cite_after_join_with_brackets(
                            "aghaeipoor_mokblmoms_2019",
                            "zhou_reinforcement_2009",
                        ),
                        "}",
                        color=BLACK,
                        font_size=36,
                    ),
                ),
                # "NFN research is often specific to a certain task",
                # ItemizedList(
                #     items=[
                #         "(e.g., supervised or reinforcement learning)",
                #         bib.slide_short_cite("aghaeipoor_mokblmoms_2019"),
                #         bib.slide_short_cite("zhou_reinforcement_2009"),
                #     ]
                # ),
            ]
        ),
    )
    kwargs = {
        "color": DARK_BLUE,
        "opacity": 0.0,
        "font_size": 30,
    }
    remark_block = ExampleBlock(
        title="Solutions",
        content=AdvantagesList(
            items=[
                VGroup(
                    CitedTex(
                        "\\justifying {Data-driven construction ",
                        bib.slide_short_cite_after_join_with_brackets(
                            "hostetter2023leveraging",
                            "hostetter2023latent",
                        ),
                        "}",
                        color=BLACK,
                        font_size=36,
                    ),
                ),
                VGroup(
                    CitedTex(
                        "\\justifying {Capable of adding new knowledge just in time ",
                        bib.slide_short_cite_after_join_with_brackets(
                            "hostetter2023self",
                        ),
                        "}",
                        color=BLACK,
                        font_size=36,
                    ),
                ),
                VGroup(
                    CitedTex(
                        "\\justifying {Task-independent (i.e., gradient-based learning) ",
                        bib.slide_short_cite_after_join_with_brackets(
                            "gradient_based_neuroplastic_adaptation_2025",
                        ),
                        "}",
                        color=BLACK,
                        font_size=36,
                    ),
                ),
            ]
        ),
    )

    return SlideWithBlocks(
        title="Neuro-Fuzzy Networks (NFNs)",
        subtitle=None,
        blocks=[example_block, alert_block, remark_block],
    )


if __name__ == "__main__":
    pros_and_cons().render()
