from manim import *

class AreaCirculo(MovingCameraScene):

    def construct(self):
        
        raio = 2
        num_setores = 200

        circulo = Circle(radius=raio, color=BLUE)
        self.play(Create(circulo))
        self.wait(2)

        setores = VGroup(*[
            Sector(
                radius=raio,
                angle=TAU/num_setores,
                start_angle=i*TAU/num_setores,
                fill_opacity=0.6,
                color=BLUE
            )
            for i in range(num_setores)
        ])

        self.play(Create(setores))
        self.wait(2)

       