"""
Facade Design Pattern

The Facade pattern is a structural design pattern that provides a simplified, unified interface to a more complex
subsystem of classes.
It acts as a "front-facing" entry point, making the subsystem easier to use

Goal: Provide a simple, single entry point to a complex system

Why: To hide the complexity of a system and provide a more user-friendly interface. It also decouples the client from
the internal workings of the system, making it easier to modify the system later

How: A Facade class provides a simple interface and delegates the client's requests to the appropriate objects within
the complex Subsystem. The client only interacts with the Facade, not the underlying subsystem
"""


class BreadSlice:
    def __init__(self, state: str = "untoasted") -> None:
        self.state = state

    def __str__(self) -> str:
        return f"Bread slice is {self.state}"


class DysonSphereOwen:
    def toast(self, bread_slice: BreadSlice) -> None:
        print("Harnessing the power of a star to toast the bread...")
        if bread_slice.state != "buttered":
            self.implode()

        bread_slice.state = "toasted"

    @staticmethod
    def implode() -> float:
        return True / 0


class ButteringRitual:
    def butter(self, bread_slice: BreadSlice) -> None:
        print("Performing an ancient ritual to butter the bread...")
        bread_slice.state = "buttered"


class SimpleToasterFacade:
    """
    The SimpleToasterFacade provides a simplified interface to a complex toaster subsystem.
    It hides the intricate details of toasting operations, allowing clients to perform common tasks like 'toast_bread'
    with a single method
    """

    def __init__(self) -> None:
        self.dyson_sphere_owen = DysonSphereOwen()
        self.buttering_ritual = ButteringRitual()

    def toast_bread(self, bread_slice: BreadSlice) -> None:
        print("Preparing the ultimate toast...")
        self.buttering_ritual.butter(bread_slice)
        self.dyson_sphere_owen.toast(bread_slice)
        print("The ultimate toast is ready!")


if __name__ == "__main__":
    bread = BreadSlice()
    print(bread)

    toaster = SimpleToasterFacade()
    toaster.toast_bread(bread)

    print(bread)
