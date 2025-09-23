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
                VGroup(Tex(r"\textbf{Reliable}", color=BLACK, font_size=42)),
                ItemizedList(
                    items=[
                        VGroup(
                            CitedTex(
                                "\\justifying {Student learning ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "abdelshiheed2023leveraging",
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                        VGroup(
                            CitedTex(
                                "\\justifying {Septic shock ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "dqn_septic_shock",
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                        VGroup(
                            CitedTex(
                                "\\justifying {Complex games (e.g., Go) ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "silver2016mastering",
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                    ]
                ),
                VGroup(Tex(r"\textbf{Flexible}", color=BLACK, font_size=42)),
                ItemizedList(
                    items=[
                        VGroup(
                            CitedTex(
                                "\\justifying {Network morphism (i.e., neurogenesis) ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "draelos_neurogenesis_2016", "maile_when_2022"
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                    ]
                ),
                VGroup(Tex(r"\textbf{Generalizable}", color=BLACK, font_size=42)),
                ItemizedList(
                    items=[
                        VGroup(
                            CitedTex(
                                "\\justifying {Supervised learning ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "bolat_interpreting_2020",
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                        VGroup(
                            CitedTex(
                                "\\justifying {Online reinforcement learning ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "jaderberg_reinforcement_2016",
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                        VGroup(
                            CitedTex(
                                "\\justifying {Offline reinforcement learning ",
                                bib.slide_short_cite_after_join_with_brackets(
                                    "levine_offline_2020",
                                ),
                                "}",
                                color=BLACK,
                                font_size=36,
                            ),
                        ),
                        VGroup(Tex("and more...", color=BLACK, font_size=36)).arrange(
                            RIGHT
                        ),
                    ],
                ),
            ]
        ),
    )

    _BEGIN_DOCUMENT = r"\begin{document}\begin{frame}"
    _END_DOCUMENT = r"\end{frame}\end{document}"

    class BeamerTemplate(TexTemplate):

        @property
        def body(self) -> str:
            """The entire TeX template."""
            return self._body or "\n".join(
                filter(
                    None,
                    [
                        r"""
                        \documentclass[beamer]\usetheme{Boadilla}\usecolortheme[named=purple]{structure}
                        """,
                        self.preamble,
                        r"""
                            \title{Title for a minimal beamer presentation}	% Presentation title
                            \author{Author One}								% Presentation author
                            \institute{Name of institution}					% Author affiliation
                            \date{\today}									% Today's date	
                        """,
                        _BEGIN_DOCUMENT,
                        self.post_doc_commands,
                        self.placeholder_text,
                        _END_DOCUMENT,
                    ],
                )
            )

    arrow_template = TexTemplate()
    arrow_template.add_to_preamble(r"\usepackage{enumitem}")
    arrow_template.add_to_preamble(r"\newlist{arrowlist}{itemize}{1}")
    arrow_template.add_to_preamble(r"\setlist[arrowlist]{label=$\Rightarrow$}")
    arrow_template.add_to_preamble(r"\newlist{prolist}{itemize}{1}")
    arrow_template.add_to_preamble(r"\setlist[prolist]{label=+}")
    arrow_template.add_to_preamble(r"\newlist{conlist}{itemize}{1}")
    arrow_template.add_to_preamble(r"\setlist[conlist]{label=-}")

    alert_block = AlertBlock(
        title="Disadvantages",
        content=DisadvantagesList(
            items=[
                VGroup(
                    CitedTex(
                        "\\justifying {Sample inefficient ",
                        bib.slide_short_cite_after_join_with_brackets(
                            "efficient_processing_of_dnns",
                        ),
                        "}",
                        color=BLACK,
                        font_size=36,
                    ),
                ),
                VGroup(
                    CitedTex(
                        "\\justifying {Black-box ",
                        bib.slide_short_cite_after_join_with_brackets(
                            "wang_explaining_2021",
                        ),
                        "}",
                        color=BLACK,
                        font_size=36,
                    ),
                ),
                # the following works incredibly well
                # todo: eliminate use of "hacks" and switch to LaTeX environments, only
                # VGroup(
                #     Tex(
                #         r"""
                #         \begin{itemize}
                #         \item test 1
                #         \item test 2
                #         \end{itemize}
                #         """,
                #         color=BLACK,
                #         font_size=36,
                #     )
                # ),
                # VGroup(
                #     # this works!
                #     # Tex(
                #     #     r"""
                #     #     \begin{itemize}%[leftmargin=1em]
                #     #     \renewcommand{\labelitemi}{$\Rightarrow$}
                #     #         \item test 1
                #     #         \item test 2
                #     #     \end{itemize}
                #     #     """,
                #     #     color=BLACK,
                #     #     font_size=36,
                #     #     # tex_template=BeamerTemplate(),
                #     # )
                #     # this also works (more reusable)!
                #     Tex(
                #         r"""
                #         \begin{arrowlist}[itemsep=-0.25cm,parsep=0cm]
                #         % \setlength{\itemsep}{0pt}
                #         \item test 1
                #         \begin{enumerate}[itemsep=0cm,parsep=0cm]
                #         \item test a
                #         \item test b
                #         \end{enumerate}
                #         \item test 2
                #         \end{arrowlist}
                #         """,
                #         color=BLACK,
                #         font_size=36,
                #         tex_template=arrow_template,
                #     )
                # ),
                # "Relies upon large quantities of data",
                # bib.slide_short_cite("efficient_processing_of_dnns"),
                # "Difficult to interpret (i.e., black-box)",
                # bib.slide_short_cite("wang_explaining_2021"),
            ]
        ),
    )
    return SlideWithBlocks(
        title="Deep Neural Networks (DNNs)",
        subtitle=None,
        blocks=[example_block, alert_block],
    )


if __name__ == "__main__":
    beamer_slide = pros_and_cons()
    beamer_slide.render()
