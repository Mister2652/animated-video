from manim import *
import random

class video(Scene):
    def construct(self):

        # 1. Animated introduction
        title = Text(
            "WELCOME TO MANIM",
            gradient=(BLUE, PURPLE)
        ).scale(0.9)

        self.play(
            AddTextLetterByLetter(title),
            run_time=2
        )

        self.play(
            Indicate(title, color=YELLOW)
        )

        self.play(
            FadeOut(title)
        )

        # 2. Create a colorful circle
        c = Circle(
            radius=1,
            color=RED,
            fill_opacity=1
        )

        self.play(
            GrowFromCenter(c),
            run_time=1.5
        )

        # 3. Add surrounding rings
        rings = VGroup(*[
            Circle(
                radius=1.3 + i * 0.2,
                color=BLUE,
                stroke_opacity=0.5
            )
            for i in range(3)
        ])

        self.play(
            Create(rings),
            run_time=2
        )

        self.play(
            Rotate(rings, angle=TAU),
            Rotate(c, angle=TAU),
            run_time=2
        )

        self.play(FadeOut(rings))

        # 4. Move circle around the screen
        positions = [
            RIGHT * 3,
            UP * 2,
            LEFT * 3,
            DOWN * 2,
            ORIGIN
        ]

        for position in positions:
            self.play(
                c.animate.move_to(position),
                run_time=0.5
            )

        # 5. Transform circle into square
        square = Square(
            side_length=2,
            color=BLUE,
            fill_opacity=1
        )

        self.play(
            Transform(c, square),
            run_time=1.5
        )

        # 6. Rotate and scale square
        self.play(
            c.animate.rotate(PI).scale(1.5),
            run_time=2
        )

        # 7. Smooth color transition
        self.play(
            c.animate.set_color(GREEN),
            run_time=1
        )

        self.play(
            c.animate.set_color(YELLOW),
            run_time=1
        )

        # 8. Transform into triangle
        triangle = Triangle(
            color=PURPLE,
            fill_opacity=1
        ).scale(1.5)

        self.play(
            Transform(c, triangle),
            run_time=2
        )

        # 9. Transform into star
        star = Star(
            n=7,
            color=GOLD,
            fill_opacity=1
        ).scale(1.5)

        self.play(
            Transform(c, star)
        )

        # 10. Spin the star
        self.play(
            Rotate(c, angle=TAU * 2),
            run_time=3,
            rate_func=smooth
        )

        # 11. Create an explosion of particles
        particles = VGroup()

        for i in range(25):

            dot = Dot(
                point=ORIGIN,
                color=random.choice([
                    RED, BLUE, GREEN,
                    YELLOW, PURPLE, ORANGE
                ]),
                radius=0.08
            )

            particles.add(dot)

        self.play(
            FadeOut(c),
            FadeIn(particles)
        )

        animations = []

        for particle in particles:

            direction = np.array([
                random.uniform(-5, 5),
                random.uniform(-3, 3),
                0
            ])

            animations.append(
                particle.animate.shift(direction).set_opacity(0)
            )

        self.play(
            *animations,
            run_time=2
        )

        self.remove(particles)

        # 12. Animated final text
        final_text = Text(
            "HELLO WORLD!",
            gradient=(BLUE, GREEN, YELLOW)
        ).scale(1.2)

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

        # 13. Final animation
        self.play(
            FadeOut(
                final_text,
                shift=UP
            ),
            run_time=2
        )

        self.wait(1)