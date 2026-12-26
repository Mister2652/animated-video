# Run: python -m manim -pql first.py video

from manim import *


class video(Scene):
    def construct(self):

        # =====================================
        # PART 1: CREATE A CIRCLE
        # =====================================

        c = Circle(color=RED, fill_opacity=1)

        self.play(Create(c))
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

        # =====================================
        # PART 2: CIRCLE INTO SQUARE
        # =====================================

        square = Square(
            color=BLUE,
            fill_opacity=1
        )

        self.play(
            Transform(c, square),
            run_time=2
        )

        # Move the square left
        self.play(c.animate.shift(LEFT * 3))

        # Increase its size
        self.play(c.animate.scale(1.5))

        # Change its color
        self.play(c.animate.set_color(GREEN))

        # Spin the square
        self.play(
            Rotate(c, angle=TAU),
            run_time=2
        )

        # Move it back to center
        self.play(c.animate.move_to(ORIGIN))

        # =====================================
        # PART 3: TRANSFORM INTO TEXT
        # =====================================

        text = Text(
            "HELLO WORLD.\nTHIS IS A MANIM VIDEO",
            color=PURPLE
        ).scale(0.8)

        self.play(
            Transform(c, text),
            run_time=2
        )

        # Highlight text
        self.play(
            Indicate(c, color=YELLOW)
        )

        # Wiggle text
        self.play(Wiggle(c))

        # Remove text before next animation
        self.play(FadeOut(c))

        # =====================================
        # PART 4: CREATE A NEW SQUARE
        # =====================================

        s = Square(
            color=BLUE,
            fill_opacity=1
        )

        self.play(Create(s))
        self.play(Wiggle(s))

        # Move square right
        self.play(s.animate.shift(RIGHT * 2))

        # Move square up
        self.play(s.animate.shift(UP * 2))

        # Move square down
        self.play(s.animate.shift(DOWN * 2))

        # Rotate square
        self.play(
            Rotate(s, angle=PI / 2),
            run_time=2
        )

        # =====================================
        # PART 5: SQUARE INTO CIRCLE
        # =====================================

        new_circle = Circle(
            color=RED,
            fill_opacity=1
        )

        self.play(
            Transform(s, new_circle),
            run_time=2
        )

        # Move circle left
        self.play(
            s.animate.shift(LEFT * 3),
            run_time=1
        )

        # Increase circle size
        self.play(
            s.animate.scale(1.5),
            run_time=1
        )

        # Change circle color
        self.play(
            s.animate.set_color(GREEN),
            run_time=1
        )

        # =====================================
        # PART 6: FINAL CIRCLE ANIMATION
        # =====================================

        # Spin the circle
        self.play(
            Rotate(s, angle=TAU),
            run_time=2
        )

        # Move circle to center
        self.play(
            s.animate.move_to(ORIGIN),
            run_time=1.5
        )

        # Change color to yellow
        self.play(
            s.animate.set_color(YELLOW),
            run_time=1
        )

        # Wiggle circle
        self.play(Wiggle(s))

        # =====================================
        # PART 7: ENDING TEXT
        # =====================================

        ending = Text(
            "THANKS FOR WATCHING!",
            color=YELLOW
        ).scale(0.8)

        # Transform circle into ending text
        self.play(
            Transform(s, ending),
            run_time=2
        )

        # Highlight ending
        self.play(
            Indicate(s, color=BLUE),
            run_time=1.5
        )

        # Wiggle ending
        self.play(
            Wiggle(s),
            run_time=1.5
        )

        # Pause
        self.wait(1)

        # =====================================
        # PART 8: FADE OUT
        # =====================================

        self.play(
            FadeOut(s),
            run_time=2
        )

        self.wait(1)