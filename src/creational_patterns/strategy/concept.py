"""
Strategy Design Pattern

Strategy pattern allows to define a group of interchangeable algorithms and select the one you need at runtime.
It lets you vary the algorithm independently from the client that uses it.

Goal: Easily swap different algorithms at runtime

Why: Avoid complex if-else statements, add new algorithms without changing existing code, and keep algorithm details
separate from the code that uses them

How: A Context (the user) holds a Strategy Interface (a common method) which is implemented by various Concrete
Strategies (the actual algorithms)
"""

from abc import ABC, abstractmethod


class Strategy(ABC):
    @abstractmethod
    def make_noise(self):
        pass


class StrategyAAAHH(Strategy):
    def make_noise(self) -> None:
        print("AAAHH!")


class StrategyBOOOO(Strategy):
    def make_noise(self) -> None:
        print("BOOOO!")


class Context:
    def __init__(self, strategy: Strategy) -> None:
        self._strategy = strategy

    @property
    def strategy(self) -> Strategy:
        return self._strategy

    @strategy.setter
    def strategy(self, strategy: Strategy) -> None:
        self._strategy = strategy

    def run(self) -> None:
        self.strategy.make_noise()


def view(request: dict): ...


if __name__ == "__main__":
    is_halloween = True

    if is_halloween:
        context = Context(StrategyBOOOO())
    else:
        context = Context(StrategyAAAHH())

    context.run()
