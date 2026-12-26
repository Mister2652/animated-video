# Run using:
# python -m manim -pql vide.py video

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

        self.play(
            AddTextLetterByLetter(title),
            run_time=2
        )

        self.play(Indicate(title, color=YELLOW))
        self.play(Wiggle(title))
        self.play(FadeOut(title))

        # ==========================================
        # PART 2: CREATE AND MOVE A CIRCLE
        # ==========================================

        c = Circle(
            radius=1,
            color=RED,
            fill_opacity=1
        )

        self.play(GrowFromCenter(c))
        self.play(Wiggle(c))

        self.play(c.animate.shift(RIGHT * 3))
        self.play(Wiggle(c))

        self.play(c.animate.shift(UP * 2))
        self.play(Wiggle(c))

        self.play(c.animate.shift(LEFT * 3))
        self.play(Wiggle(c))

        self.play(c.animate.shift(DOWN * 2))

        # Rotate the circle
        self.play(Rotate(c, angle=PI / 2))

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

        self.play(Create(rings), run_time=2)

        self.play(
            Rotate(rings, angle=TAU),
            Rotate(c, angle=TAU),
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

        self.play(Transform(c, square))

        # Move square left
        self.play(c.animate.shift(LEFT * 3))

        # Increase size
        self.play(c.animate.scale(1.5))

        # Change color
        self.play(c.animate.set_color(GREEN))

        # Spin
        self.play(
            Rotate(c, angle=TAU),
            run_time=2
        )

        # Move back to center
        self.play(c.animate.move_to(ORIGIN))

        # ==========================================
        # PART 5: TRANSFORM INTO TEXT
        # ==========================================

        text = Text(
            "HELLO WORLD.\nTHIS IS A MANIM VIDEO",
            color=PURPLE
        ).scale(0.75)

        self.play(
            Transform(c, text),
            run_time=2
        )

        self.play(Indicate(c, color=YELLOW))
        self.play(Wiggle(c))

        # ==========================================
        # PART 6: TEXT INTO SQUARE
        # ==========================================

        new_square = Square(
            side_length=2,
            color=BLUE,
            fill_opacity=1
        )

        self.play(
            Transform(c, new_square),
            run_time=2
        )

        self.play(Wiggle(c))

        # Move the square
        self.play(c.animate.shift(RIGHT * 2))
        self.play(c.animate.shift(UP * 2))
        self.play(c.animate.shift(DOWN * 2))

        # Rotate square
        self.play(Rotate(c, angle=PI / 2))

        # ==========================================
        # PART 7: SQUARE INTO CIRCLE
        # ==========================================

        new_circle = Circle(
            radius=1,
            color=RED,
            fill_opacity=1
        )

        self.play(
            Transform(c, new_circle),
            run_time=2
        )

        # Move circle
        self.play(c.animate.shift(LEFT * 3))

        # Increase size
        self.play(c.animate.scale(1.5))

        # Change color
        self.play(c.animate.set_color(GREEN))

        self.play(
            c.animate.move_to(ORIGIN).scale(1 / 1.5),
            run_time=1.5
        )

        # ==========================================
        # PART 8: SMOOTH COLOR TRANSITIONS
        # ==========================================

        self.play(
            c.animate.set_color(BLUE),
            run_time=1
        )

        self.play(
            c.animate.set_color(YELLOW),
            run_time=1
        )

        self.play(
            c.animate.set_color(PURPLE),
            run_time=1
        )

        # ==========================================
        # PART 9: TRANSFORM INTO TRIANGLE
        # ==========================================

        triangle = Triangle(
            color=PURPLE,
            fill_opacity=1
        ).scale(1.5)

        self.play(
            Transform(c, triangle),
            run_time=2
        )

        self.play(Wiggle(c))

        self.play(
            Rotate(c, angle=TAU),
            run_time=2
        )

        # ==========================================
        # PART 10: TRANSFORM INTO 7-POINTED STAR
        # ==========================================

        star = Star(
            n=7,
            color=GOLD,
            fill_opacity=1
        ).scale(1.5)

        self.play(
            Transform(c, star),
            run_time=2
        )

        self.play(
            Rotate(c, angle=TAU * 2),
            run_time=3,
            rate_func=smooth
        )

        self.play(
            Indicate(c, color=YELLOW)
        )

        # ==========================================
        # PART 11: PARTICLE EXPLOSION
        # ==========================================

        particles = VGroup()

        for i in range(40):

            dot = Dot(
                point=ORIGIN,
                color=random.choice([
                    RED,
                    BLUE,
                    GREEN,
                    YELLOW,
                    PURPLE,
                    ORANGE,
                    PINK
                ]),
                radius=0.08
            )

            particles.add(dot)

        self.play(
            FadeOut(c),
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
        # PART 12: FINAL ANIMATED TEXT
        # ==========================================

        final_text = Text(
            "HELLO WORLD!"
        ).scale(1.2)

        final_text.set_color_by_gradient(
            BLUE,
            GREEN,
            YELLOW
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
            Circumscribe(
                final_text,
                color=YELLOW
            )
        )

        self.play(Wiggle(final_text))

        # ==========================================
        # PART 13: ENDING
        # ==========================================

        ending = Text(
            "THANKS FOR WATCHING!"
        ).scale(0.8)

        ending.set_color_by_gradient(
            PURPLE,
            BLUE,
            GREEN
        )

        self.play(
            ReplacementTransform(final_text, ending),
            run_time=2
        )

        self.play(
            Indicate(ending, color=YELLOW)
        )

        self.wait(1)

        self.play(
            FadeOut(ending, shift=UP),
            run_time=2
        )

        self.wait(1)
