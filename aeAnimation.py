from manim import *

class MyAnimation_2(Scene):
    def construct(self):
        plane = NumberPlane()
        self.add(plane)

        text1 = Text("Day 1\nCreate", font_size=36)
        text2 = Text("Day 2\nPost", font_size=36)

        left_bar = Rectangle(width=1, height=4, color=WHITE,
                             fill_opacity=1)
        right_bar = Rectangle(width=1, height=4,
                              color=WHITE, fill_opacity=1)

        left_bar.move_to(LEFT * 4)
        right_bar.move_to(RIGHT * 4)

        shrunk_right_bar_tmp = Rectangle(width=1, height=0.4,
                                         color=WHITE, fill_opacity=1)

        shrunk_right_bar_tmp.move_to(RIGHT * 4 + DOWN * 1.8)

        self.play(Write(VGroup(text1, text2).arrange(buff=2.5)))
        self.wait(1)
        self.play(DrawBorderThenFill(VGroup(left_bar, right_bar)))
        self.wait(1)
        self.play(ReplacementTransform(right_bar, shrunk_right_bar_tmp))
        self.wait(2)

        shrunk_right_bar_1 = Rectangle(width=1, height=0.4,
                                       color=WHITE, fill_opacity=1)
        shrunk_right_bar_2 = Rectangle(width=1, height=0.4,
                                       color=WHITE, fill_opacity=1)
        shrunk_right_bar_3 = Rectangle(width=1, height=0.4,
                                       color=WHITE, fill_opacity=1)

        shrunk_right_bar_1.move_to(RIGHT * 4 + DOWN * 1.8)
        shrunk_right_bar_2.move_to(DOWN * 1.8)
        shrunk_right_bar_3.move_to(LEFT * 4 + DOWN * 1.8)

        group1 = VGroup(text1, text2, left_bar)

        group2 = VGroup(shrunk_right_bar_1,
                        shrunk_right_bar_2, shrunk_right_bar_3)

        animations1 = [
            group1.animate.shift(LEFT * 2).set_opacity(0),
            FadeIn(group2[0]),
            shrunk_right_bar_tmp.animate.set_opacity(0),
            FadeIn(group2[1], target_position=shrunk_right_bar_1),
            FadeIn(group2[2], target_position=shrunk_right_bar_1)
        ]

        self.play(AnimationGroup(*animations1))

        videos = ["video 3", "video 2", "video 1"]
        views1 = ["44 views", "72 views", "23 views"]

        video_animations = [
            FadeIn(Text(video, font_size=24).next_to(rec, DOWN, buff=0.3))
            for video, rec in zip(videos, group2)
        ]

        views_labels = [
            FadeIn(MarkupText(view, font_size=24).next_to(rec, UP, buff=4))
            for view, rec in zip(views1, group2)
        ]

        self.play(AnimationGroup(*video_animations, *views_labels))

        self.wait(1)

        grown_right_bar_1 = Rectangle(width=1, height=2,
                                      color=WHITE, fill_opacity=1)
        grown_right_bar_2 = Rectangle(width=1, height=4,
                                      color=WHITE, fill_opacity=1)
        grown_right_bar_3 = Rectangle(width=1, height=1.5,
                                      color=WHITE, fill_opacity=1)

        grown_right_bar_1.move_to(RIGHT * 4 + DOWN)
        grown_right_bar_2
        grown_right_bar_3.move_to(LEFT * 4 + DOWN * 1.25)

        grown_bars = VGroup(grown_right_bar_1,
                            grown_right_bar_2, grown_right_bar_3)

        bar_animations = [
            ReplacementTransform(old_bar, new_bar)
            for old_bar, new_bar in zip(group2, grown_bars)
        ]

        self.play(AnimationGroup(*bar_animations))
        self.wait(2)