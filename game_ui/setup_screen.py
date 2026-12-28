from . import Screen
from print_functions import clear, input_any_key
from conf_loader import get_configurations, save_configurations
import questionary
import math

NEIGHBOURHOOD_SIZES = [3, 5, 7]

class SetupScreen(Screen):
    def __init__(self, master):
        self.latest_configurations = get_configurations()
        self.current_configurations = self.latest_configurations.copy()
        super().__init__(master)

    def start(self):
        self.setting_choices = [
            "U neighborhood size",
            "U weight",
            "D weight",
            "R weight",
            "Save changes",
            "Return"
        ]

    def save_changes(self):
        # Getting simplest weight representations
        divisor = math.gcd(*[self.current_configurations[f"{x}_WEIGHT"] for x in "UDR"])
        self.current_configurations["U_WEIGHT"] //= divisor
        self.current_configurations["D_WEIGHT"] //= divisor
        self.current_configurations["R_WEIGHT"] //= divisor

        # Saving to file
        save_configurations(self.current_configurations)
        self.latest_configurations = self.current_configurations.copy()

    def adjust_neighbourhood_size(self):
        choices = [f"{size}x{size}" for size in NEIGHBOURHOOD_SIZES]
        size_index = choices.index(questionary.select(
            choices=choices,
            message="Select neighbourhood size:"
        ).unsafe_ask())
        self.current_configurations["U_NEIGHBORHOOD_SIZE"] = NEIGHBOURHOOD_SIZES[size_index]
        print(self.current_configurations["U_NEIGHBORHOOD_SIZE"], self.latest_configurations["U_NEIGHBORHOOD_SIZE"])

    def adjust_weight(self, weight_of: str):
        while True:
            user = input("Enter relative weight: ").strip()
            if not user:
                print("Please enter the relative weight.\n")
                continue

            try:
                weight = int(user)
            except ValueError:
                print("Please enter a valid number.\n")
                continue

            self.current_configurations[f"{weight_of}_WEIGHT"] = weight
            return

    def weights_are_relatively_equal(self, key_1: str, key_2: str) -> bool:
        if self.current_configurations[key_1] == 0:
            return self.latest_configurations[key_1] == 0

        if self.latest_configurations[key_1] == 0:
            return self.current_configurations[key_1] == 0

        else:
            quotient_1 = self.current_configurations[key_1] / self.latest_configurations[key_1]
            quotient_2 = self.current_configurations[key_2] / self.latest_configurations[key_2]
            return abs(quotient_1 - quotient_2) < 1e-5

    def are_weights_equivalent(self) -> bool:
        condition_1 = self.weights_are_relatively_equal("U_WEIGHT", "D_WEIGHT")
        condition_2 = self.weights_are_relatively_equal("U_WEIGHT", "R_WEIGHT")
        return condition_1 and condition_2

    def are_configurations_equivalent(self) -> bool:
        return self.are_weights_equivalent() and self.current_configurations["U_NEIGHBORHOOD_SIZE"] == self.latest_configurations["U_NEIGHBORHOOD_SIZE"]

    def valid_to_save(self) -> bool:
        total = sum(self.current_configurations[f"{x}_WEIGHT"] for x in "UDR")
        return total != 0

    def draw(self):
        clear()
        neighbourhood_size = self.current_configurations.get("U_NEIGHBORHOOD_SIZE")
        print("For details, you are encouraged to browse the repository page to understand how the parameters affect the AI.\n\nYour current configurations are as follows:")
        print(f"U neighbourhood size: {neighbourhood_size}x{neighbourhood_size}")
        for letter in "UDR":
            print(f"{letter} weight: {self.current_configurations.get(f'{letter}_WEIGHT')}")
        print()

        user_input = self.setting_choices.index(questionary.select(
            choices=self.setting_choices,
            message="What would you like to adjust?"
        ).unsafe_ask())

        match user_input:
            case 0:
                self.adjust_neighbourhood_size()

            case 1:
                self.adjust_weight("U")

            case 2:
                self.adjust_weight("D")

            case 3:
                self.adjust_weight("R")

            case 4:
                if self.valid_to_save():
                    self.save_changes()
                else:
                    print("The relative weights must not add up to zero.")

                input_any_key("Press any key to continue.")

            case 5:
                must_return = False
                if not self.are_configurations_equivalent():
                    if not self.valid_to_save():
                        if questionary.select(
                            choices=["No", "Yes"],
                            message="Your choices cannot be saved because the relative weights cannot add up to zero.\nReturn anyway?"
                        ).unsafe_ask() == "Yes":
                            self.is_running = False
                            self.master.make_start_screen()
                        else:
                            must_return = True
                    else:
                        if questionary.select(
                            choices=["No", "Yes"],
                            message="Do you want to save your changes?"
                        ).unsafe_ask() == "Yes":
                            self.save_changes()
                if not must_return:
                    self.is_running = False
                    self.master.make_start_screen()
