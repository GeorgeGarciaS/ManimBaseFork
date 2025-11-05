# Auto-generated file for BitExamples from qc_supplements.py
# NOTE: Regenerate by running the tool; manual edits may be overwritten.

from manim_imports_ext import *

# ---- Dependent classes ----


# ---- Dependent functions ----
def get_bit_circuit(n_bits=4):
    circuit = SVGMobject("BitCircuit")
    circuit.set_stroke(WHITE, 2)
    circuit[-2:].set_fill(WHITE, 1)
    result = circuit.get_grid(1, n_bits, buff=0)
    return result

# ---- Class ----
class BitExamples(InteractiveScene):
    def construct(self):
        ## Preview
        # All bits
        circuit = get_bit_circuit(1)
        circuit.to_edge(LEFT, buff=0.75).to_edge(DOWN, buff=0.25)

        switch = SVGMobject("light_switch")
        switch.set_height(1.5)
        switch.to_corner(UL)
        switch.match_x(circuit)
        switch.set_fill(GREY_B)
        switch.flip(RIGHT)

        coins = Circle(radius=0.5).replicate(2)
        for coin, color, letter in zip(coins, [RED_E, BLUE_E], "TH"):
            coin.set_fill(color, 1)
            coin.set_stroke(WHITE, 2)
            coin.add(Text(letter).move_to(coin))
        coins.set_y(0).match_x(circuit)
        coins[1].flip(RIGHT)
        coins.apply_depth_test()
        op_tracker = ValueTracker(0)

        def update_coins(coins):
            index = int(op_tracker.get_value() > 0.5)
            coins[index].set_opacity(1)
            coins[1 - index].set_opacity(0)

        coins.add_updater(update_coins)

        self.play(
            Write(circuit, lag_ratio=1e-2),
            Write(switch, lag_ratio=1e-2),
            FadeIn(coins),
        )
        switch.flip(RIGHT)
        self.play(
            Rotate(coins, PI, axis=RIGHT),
            op_tracker.animate.set_value(1),
        )
        self.wait()
