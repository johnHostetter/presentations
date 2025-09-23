from typing import Set

import numpy as np
import torch
from manim import (BLACK, DL, ORIGIN, UP, WHITE, Axes, Create, FadeIn, FadeOut,
                   Text, Unwrite, VGroup, Write, config)
from manim_beamer import MANIM_BLUE
from manim_slides import Slide
from manim_timeline import ItemColor
from soft.datasets import LabeledDataset
from soft.fuzzy.logic.rules import LinguisticVariables, Rule
from soft.fuzzy.logic.rules.creation.wang_mendel import wang_mendel_method
from soft.fuzzy.relation.continuous.tnorm import TNorm
from soft.fuzzy.sets.continuous.abstract import ContinuousFuzzySet
from soft.fuzzy.sets.continuous.impl import Gaussian
from soft.fuzzy.unsupervised.cluster.online.ecm import LabeledClusters
from soft.fuzzy.unsupervised.cluster.online.ecm import \
    apply_evolving_clustering_method as ECM
from soft.fuzzy.unsupervised.granulation.online.clip import \
    apply_categorical_learning_induced_partitioning as CLIP
from soft.utilities.reproducibility import load_configuration, set_rng

from src.manim_presentation.utils import get_project_root
from src.oral_proposal.methods.common import (display_cart_pole,
                                              get_data_and_env)

set_rng(0)
config.disable_caching = True  # may need to disable caching for the timeline
config.background_color = WHITE
light_theme_style = {
    "fill_color": BLACK,
    "background_stroke_color": WHITE,
}


class ShortWMDemo(Slide):
    def __init__(self, **kwargs):
        super().__init__()
        # background = ImageMobject("background.png").scale(2).set_color("#FFFFFF")
        # self.add(background)

    def make_fuzzy_set(self, ax, center, width, label=None):
        min_x: float = ax.x_range[0]
        max_x: float = ax.x_range[1]
        step_val: float = (max_x - min_x) / 100  # the default is 1.0
        gaussian_graph = ax.plot(
            lambda x: Gaussian(
                centers=center.cpu().detach().unsqueeze(0).numpy(),
                widths=width.cpu().detach().unsqueeze(0).numpy(),
                device="cuda",
            )(torch.tensor(x, device="cuda")).degrees.item(),
            x_range=(min_x, max_x, step_val),
            stroke_color=MANIM_BLUE,
        )
        return gaussian_graph

    def construct(self):
        self.draw(origin=ORIGIN, scale=1.0)

    def draw(self, origin, scale, target_scene=None, animate=True):
        if target_scene is None:
            target_scene = self

        if False:
            method = (
                Text("Wang-Mendel Method", color=str(BLACK))
                .scale(scale_factor=scale)
                .move_to(origin)
            )

            if not animate:
                target_scene.add(method)
                return

            self.play(Write(method, run_time=1))
            self.wait(3)
            self.next_slide()
            self.play(FadeOut(method))
        _, env = get_data_and_env(n_samples=200)
        self.env_img = (
            display_cart_pole(env, env.state, scale=scale, add_border=False)
            .scale(1)
            .shift(UP * 1.1)
        )
        self.fuzzy_sets = {}
        my_config = load_configuration(
            file_name=get_project_root().parent / "YACS" / "default_configuration.yaml"
        )
        with my_config.unfreeze():
            my_config.fuzzy.partition.kappa = 0.1
            my_config.fuzzy.partition.epsilon = 0.8
            my_config.clustering.distance_threshold = 0.5

        # override the dataset with artificial data for demo purposes
        X = torch.Tensor(
            [
                [1.6459, -1.3602, 0.3446, 0.5199],
                [-1.7, -1.6965, -0.0282, 0.2800],
                [0.2469, 0.0769, 0.3380, 0.4544],
                [0.4569, -0.8654, -0.3813, -0.9268],
                [-0.2188, -2.4351, -0.0729, -0.0340],
                [-0.9625, 0.3492, -0.415, -0.0562],
                [1.1404, -0.0899, 0.391, -1.8453],
                [-0.0250, 1.3694, 0.06, 0.9851],
                [0.3772, 1.1012, -0.14, 0.0376],
                [-2.0, 1.2358, 0.178, 0.5255],
            ]
        )

        linguistic_variables: LinguisticVariables = CLIP(
            LabeledDataset(data=X, labels=None), my_config, device="cuda"
        )

        X = X[:5, :]  # keep only the first 5 exemplars to make the demo faster
        terms: List[Gaussian] = linguistic_variables.inputs
        sorted_terms = []
        for term in terms:
            result = term.get_centers().sort()
            # term.centers = torch.nn.Parameter(result.values)
            # term.widths = torch.nn.Parameter(term.widths[result.indices])
            # term._centers = torch.nn.ParameterList([term.make_parameter(result.values)])
            # term._widths = torch.nn.ParameterList([term.make_parameter(term.get_widths()[result.indices])])
            widths = term.get_widths().detach().cpu().numpy()[0]
            width_indices = result.indices[0].cpu().numpy()
            sorted_terms.append(
                Gaussian(
                    centers=result.values.detach().cpu().numpy()[0],
                    widths=np.array([widths[idx] for idx in width_indices]),
                    device="cuda",
                )
            )
        terms = sorted_terms
        # reset the linguistic variables
        linguistic_variables = LinguisticVariables(inputs=terms, targets=[])

        # labeled_clusters: LabeledClusters = ECM(
        #     SupervisedDataset(inputs=X, targets=None), my_config
        # )
        # exemplars = labeled_clusters.clusters.centers.detach().numpy()

        exemplars = X

        attributes = [
            "Cart Position",
            "Cart Velocity",
            "Pole Angle",
            "Pole Angular Velocity",
        ]

        linguistic_terms = []
        for idx, term in enumerate(terms):
            if idx == 0:  # cart position
                if term.get_centers()[0].shape[0] == 2:
                    linguistic_terms.append(["Left", "Right"])
                elif term.get_centers()[0].shape[0] == 3:
                    linguistic_terms.append(["Left", "Center", "Right"])
                elif term.get_centers()[0].shape[0] == 4:
                    linguistic_terms.append(
                        ["Far Left", "Left", "Center", "Somewhat Far Right"]
                    )
            elif idx == 1 or idx == 3:  # cart velocity or pole angle velocity
                if term.get_centers()[0].shape[0] == 2:
                    linguistic_terms.append(["Low", "High"])
                elif term.get_centers()[0].shape[0] == 3:
                    linguistic_terms.append(["Low", "Moderate", "High"])
                elif term.get_centers()[0].shape[0] == 4:  # idx == 1
                    linguistic_terms.append(
                        ["Very Negative", "Negative", "Near Zero", "Positive"]
                    )
                elif term.get_centers()[0].shape[0] == 5:  # idx == 3
                    linguistic_terms.append(
                        [
                            "Very Negative",
                            "Negative",
                            "Near Zero",
                            "Somewhat Positive",
                            "Positive",
                        ]
                    )
            elif idx == 2:  # pole angle
                if term.get_centers()[0].shape[0] == 2:
                    linguistic_terms.append(
                        ["Left of the Vertical", "Right of the Vertical"]
                    )
                elif term.get_centers()[0].shape[0] == 3:
                    linguistic_terms.append(
                        ["Left of the Vertical", "Near Zero", "Right of the Vertical"]
                    )
                elif term.get_centers()[0].shape[0] == 4:
                    linguistic_terms.append(
                        [
                            "Left of the Vertical",
                            "Near Zero",
                            "Slightly Right of the Vertical",
                            "Right of the Vertical",
                        ]
                    )

        axes = []
        old_axes = None
        for var_idx, variable in enumerate(terms):
            x_min, x_max = X[:, var_idx].min().item(), X[:, var_idx].max().item()
            ax = Axes(
                (x_min, x_max),
                (0, 1),
                x_length=3,
                y_length=2,
                axis_config=dict(
                    stroke_color=BLACK,
                    stroke_width=3,
                    numbers_to_exclude=[0],
                ),
            )
            axes.append(ax)
            if old_axes is None:
                ax.to_corner(DL)
            else:
                ax.next_to(old_axes)
            attribute_title = Text(attributes[var_idx], font_size=20, color=str(BLACK))
            attribute_title.next_to(ax, UP)
            # self.play(Create(VGroup(ax, attribute_title)))

            gaussian_graphs = []
            for idx, center in enumerate(variable.get_centers()[0]):
                width = variable.get_widths()[0][idx]
                if var_idx not in self.fuzzy_sets:
                    self.fuzzy_sets[var_idx] = {"center": [], "plot": []}
                self.fuzzy_sets[var_idx]["center"].append(center.item())
                gaussian_graph = self.make_fuzzy_set(axes[var_idx], center, width)
                self.fuzzy_sets[var_idx]["plot"].append(gaussian_graph)
                gaussian_graphs.append(gaussian_graph)

            self.play(Create(VGroup(ax, attribute_title, *gaussian_graphs)))

            old_axes = ax
        self.play(FadeIn(self.env_img))

        animated_rules = []
        old_rules, output_rules = set(), set()
        for idx, exemplar in enumerate(exemplars):
            selected_exemplars = exemplars[: idx + 1]
            new_rules: Set[Rule] = wang_mendel_method(
                dataset=LabeledDataset(data=selected_exemplars, labels=None),
                linguistic_variables=linguistic_variables,
                t_norm=TNorm.PRODUCT,
            )
            diff_rules: List[Rule] = [
                rule for rule in new_rules if rule.premise not in old_rules
            ]
            if len(diff_rules) == 0:
                continue  # no new rule, skip

            new_rule = diff_rules.pop()
            new_rule = list(new_rule.premise)
            new_rule.sort(key=lambda element: element[0])
            animated_rule = []
            for idx, var_term in enumerate(new_rule):
                var_idx = var_term[0]
                term_idx = var_term[1]
                animated_rule.append((var_idx, term_idx))

            old_rules.add(frozenset(new_rule))
            animated_rules.append(animated_rule)

            rule = ""
            new_state = []
            animations, areas = [], []
            debug_txt = []
            for var_idx, term_idx in animated_rule:
                debug_txt.append(term_idx)
                if var_idx >= len(attributes) - 1:
                    print(f"var_idx exceeds attributes {var_idx} {len(attributes)}")
                if var_idx >= len(linguistic_terms):
                    print(
                        f"var_idx exceeds linguistic terms {var_idx} {len(linguistic_terms)}"
                    )
                if term_idx >= len(linguistic_terms[var_idx]):
                    print(
                        f"term_idx exceeds linguistic terms {term_idx} {len(linguistic_terms[var_idx])}"
                    )
                rule += (
                    attributes[var_idx] + " is " + linguistic_terms[var_idx][term_idx]
                )
                if var_idx + 1 < len(animated_rule):
                    rule += " and\n"
                center = self.fuzzy_sets[var_idx]["center"][term_idx]
                fuzzy_set = self.fuzzy_sets[var_idx]["plot"][term_idx]
                new_center = terms[var_idx].get_centers()[0][term_idx].item()
                assert center == new_center
                new_state.append(new_center)
                animations.append(fuzzy_set.animate.set_color(ItemColor.ACTIVE_2))
                # self.play(fuzzy_set.animate.set_fill('#FFA500', 0.7))
                # calculate area under the curve
                ax = axes[var_idx]
                print(var_idx)
                x_min, x_max = X[:, var_idx].min().item(), X[:, var_idx].max().item()
                area = ax.get_area(
                    fuzzy_set,
                    x_range=(x_min, x_max),
                    color=str(ItemColor.ACTIVE_2),
                    opacity=0.4,
                )  # .round_corners(radius=0.1, components_per_rounded_corner=3)
                areas.append(area)
                animations.append(FadeIn(area))

            # debug_txt = Text(str(tuple(debug_txt)) + f" ({exemplar})", color=ItemColor.BACKGROUND)
            # self.add(debug_txt)

            # new_state = np.array(new_state)
            new_state = exemplar
            stacked_state = np.stack(
                [env.state, new_state]
            )  # current state is top row, new state is bottom row
            intermediate_states = []
            for col_idx in range(stacked_state.shape[1]):
                # generate num intermediate states
                n_frames = 30
                attr_transitions = np.linspace(
                    stacked_state[:, col_idx][0],
                    stacked_state[:, col_idx][1],
                    num=n_frames,
                )
                intermediate_states.append(attr_transitions)
            intermediate_states = np.array(intermediate_states).T
            for intermediate_state in intermediate_states:
                new_env_img = (
                    display_cart_pole(
                        env, intermediate_state, scale=scale, add_border=False
                    )
                    .scale(1)
                    .shift(UP * 1.1)
                )
                self.env_img.become(new_env_img)
                self.wait(1e-1)

            new_env_img = (
                display_cart_pole(env, new_state, scale=scale, add_border=False)
                .scale(1)
                .shift(UP * 1.1)
            )
            self.env_img.become(new_env_img)
            self.wait(1e-1)

            text_rule = Text(rule, font_size=24, color=str(BLACK))
            text_rule.to_edge(UP)
            animations.append(Write(text_rule, run_time=3))
            self.play(*animations)
            self.wait(5)
            self.next_slide()
            animations = []
            for var_idx, term_idx in animated_rule:
                animations.append(
                    self.fuzzy_sets[var_idx]["plot"][term_idx].animate.set_color(
                        ItemColor.INACTIVE_2
                    )
                )
                animations.append(FadeOut(areas[var_idx]))
            animations.append(Unwrite(text_rule, run_time=1))
            self.play(*animations)
            print(rule)
            # self.remove(debug_txt)
        self.wait(1)


if __name__ == "__main__":
    c = ShortWMDemo()
    c.render()
