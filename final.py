# Run:
# python -m manim -pql final.py video
#
# Higher quality:
# python -m manim -pqh final.py video

from manim import *
import random
import numpy as np


class video(Scene):
    def construct(self):

        random.seed(42)

        # ==========================================
        # PART 1: ANIMATED INTRODUCTION
        # ==========================================

        title = Text("WELCOME TO MANIM").scale(0.9)
        title.set_color_by_gradient(BLUE, PURPLE)

        subtitle = Text(
            "A Journey Through Animation",
            color=YELLOW
        ).scale(0.45).next_to(title, DOWN)

        self.play(
            AddTextLetterByLetter(title),
            run_time=2
        )

        self.play(FadeIn(subtitle, shift=UP))
        self.play(Indicate(title, color=YELLOW))
        self.play(Wiggle(title))

        self.play(
            FadeOut(title, shift=UP),
            FadeOut(subtitle, shift=DOWN)
        )

        # ==========================================
        # PART 2: CREATE AND MOVE A CIRCLE
        # ==========================================

        shape = Circle(
            radius=1,
            color=RED,
            fill_opacity=1
        )

        self.play(GrowFromCenter(shape))
        self.play(Wiggle(shape))

        for direction in [
            RIGHT * 3,
            UP * 2,
            LEFT * 3,
            DOWN * 2
        ]:
            self.play(
                shape.animate.shift(direction),
                run_time=0.7
            )
            self.play(Wiggle(shape), run_time=0.5)

        self.play(Rotate(shape, angle=PI / 2))

        # ==========================================
        # PART 3: COLORFUL ROTATING RINGS
        # ==========================================

        rings = VGroup(*[
            Circle(
                radius=1.3 + i * 0.2,
                color=[BLUE, PURPLE, GREEN][i],
                stroke_opacity=0.6
            )
            for i in range(3)
        ])

        self.play(Create(rings), run_time=1.5)

        self.play(
            Rotate(rings, angle=TAU),
            Rotate(shape, angle=TAU),
            run_time=2
        )

        self.play(FadeOut(rings))

        # ==========================================
        # PART 4: CIRCLE INTO SQUARE
        # ==========================================

        square = Square(
            side_length=2,
            color=BLUE,
            fill_opacity=1
        )

        self.play(
            Transform(shape, square),
            run_time=1.5
        )

        self.play(shape.animate.shift(LEFT * 3))
        self.play(shape.animate.scale(1.5))
        self.play(shape.animate.set_color(GREEN))

        self.play(
            Rotate(shape, angle=TAU),
            run_time=2
        )

        self.play(shape.animate.move_to(ORIGIN))

        # ==========================================
        # PART 5: TRANSFORM INTO TEXT
        # ==========================================

        message = Text(
            "HELLO WORLD.THIS IS A MANIM VIDEO",
            color=PURPLE
        ).scale(0.75)

        self.play(
            Transform(shape, message),
            run_time=2
        )

        self.play(Indicate(shape, color=YELLOW))
        self.play(Wiggle(shape))

        # ==========================================
        # PART 6: TEXT INTO A NEW SQUARE
        # ==========================================

        new_square = Square(
            side_length=2,
            color=BLUE,
            fill_opacity=1
        )

        self.play(
            Transform(shape, new_square),
            run_time=2
        )

        self.play(Wiggle(shape))

        self.play(shape.animate.shift(RIGHT * 2))
        self.play(shape.animate.shift(UP * 2))
        self.play(shape.animate.shift(DOWN * 2))

        self.play(
            Rotate(shape, angle=PI / 2),
            run_time=1.5
        )

        # ==========================================
        # PART 7: SQUARE INTO CIRCLE
        # ==========================================

        new_circle = Circle(
            radius=1,
            color=RED,
            fill_opacity=1
        )

        self.play(
            Transform(shape, new_circle),
            run_time=2
        )

        self.play(shape.animate.shift(LEFT * 3))
        self.play(shape.animate.scale(1.5))
        self.play(shape.animate.set_color(GREEN))

        self.play(
            Rotate(shape, angle=TAU),
            run_time=2
        )

        self.play(
            shape.animate.move_to(ORIGIN).scale(1 / 1.5),
            run_time=1.5
        )

        # ==========================================
        # PART 8: SMOOTH COLOR TRANSITIONS
        # ==========================================

        for color in [BLUE, YELLOW, PURPLE, ORANGE, GREEN]:
            self.play(
                shape.animate.set_color(color),
                run_time=0.5
            )

        self.play(Wiggle(shape))

        # ==========================================
        # PART 9: CURVED MOTION WITH TRAIL
        # ==========================================

        # Create a curved path
        path = ArcBetweenPoints(
            LEFT * 3,
            RIGHT * 3,
            angle=PI / 2
        )

        self.play(shape.animate.move_to(path.get_start()))

        # Follow the moving shape
        trail = TracedPath(
            shape.get_center,
            stroke_color=YELLOW,
            stroke_width=5,
            dissipating_time=1
        )

        self.add(trail)

        self.play(
            MoveAlongPath(shape, path),
            run_time=3,
            rate_func=smooth
        )

        self.remove(trail)

        self.play(shape.animate.move_to(ORIGIN))

        # ==========================================
        # PART 10: TRANSFORM INTO TRIANGLE
        # ==========================================

        triangle = Triangle(
            color=PURPLE,
            fill_opacity=1
        ).scale(1.5)

        self.play(
            Transform(shape, triangle),
            run_time=2
        )

        self.play(Wiggle(shape))

        self.play(
            Rotate(shape, angle=TAU),
            run_time=2
        )

        # ==========================================
        # PART 11: TRANSFORM INTO 7-POINTED STAR
        # ==========================================

        star = Star(
            n=5,
            color=GOLD,
            fill_opacity=1
        ).scale(1.5)

        self.play(
            Transform(shape, star),
            run_time=2
        )

        self.play(
            Rotate(shape, angle=TAU * 2),
            run_time=3,
            rate_func=smooth
        )

        self.play(Indicate(shape, color=YELLOW))

        # Extra flash effect
        self.play(
            Flash(
                shape.get_center(),
                color=YELLOW,
                flash_radius=2
            )
        )

        # ==========================================
        # PART 12: PARTICLE EXPLOSION
        # ==========================================

        particles = VGroup()

        for i in range(40):
            dot = Dot(
                point=shape.get_center(),
                color=random.choice([
                    RED, BLUE, GREEN,
                    YELLOW, PURPLE, ORANGE, PINK
                ]),
                radius=0.08
            )
            particles.add(dot)

        self.play(
            FadeOut(shape),
            FadeIn(particles),
            run_time=0.5
        )

        animations = []

        for particle in particles:
            direction = np.array([
                random.uniform(-5, 5),
                random.uniform(-3, 3),
                0
            ])

            animations.append(
                particle.animate
                .shift(direction)
                .set_opacity(0)
            )

        self.play(
            *animations,
            run_time=2
        )

        self.remove(particles)

        # ==========================================
        # PART 13: FINAL ANIMATED TEXT
        # ==========================================

        final_text = Text("HELLO WORLD!").scale(1.2)
        final_text.set_color_by_gradient(
            BLUE, GREEN, YELLOW
        )

        self.play(
            Write(final_text),
            run_time=2
        )

        self.play(
            final_text.animate.scale(1.3),
            rate_func=there_and_back,
            run_time=2
        )

        self.play(
            Circumscribe(final_text, color=YELLOW)
        )

        self.play(Wiggle(final_text))

        # ==========================================
        # PART 14: THANKS FOR WATCHING
        # ==========================================

        ending = Text(
            "THANKS FOR WATCHING!"
        ).scale(0.8)

        ending.set_color_by_gradient(
            PURPLE, BLUE, GREEN,RED, YELLOW, ORANGE
        )

        self.play(
            ReplacementTransform(final_text, ending),
            run_time=2
        )

        self.play(
            Indicate(ending, color=YELLOW)
        )

        self.play(
            Circumscribe(ending, color=BLUE)
        )

        self.wait(1)

        self.play(
            FadeOut(ending, shift=UP),
            run_time=2
        )

        self.wait(1)
