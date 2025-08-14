import screen_brightness_control as sbc
import re

def run(command: str = None, display: int = 0) -> str:
    try:
        if not command:
            return "No command provided."

        cmd = command.lower().strip()
        num_match = re.search(r"(\d+)", cmd)  # extract number

        if not num_match:
            return "Please provide a brightness value."

        value = int(num_match.group(1))
        value = max(0, min(100, value))  # clamp between 0–100
        current = sbc.get_brightness(display=display)[0]  # current brightness

        if cmd.startswith("if"):  # "if 20" means increase
            new_value = min(100, current + value)
        elif "decrease" in cmd or "down" in cmd or "lower" in cmd:  # decrease commands
            new_value = max(0, current - value)
        else:  # plain number sets brightness exactly
            new_value = value

        sbc.set_brightness(new_value, display=display)
        return f"Brightness set to {new_value}% on display {display}"

    except Exception as e:
        return f"Failed to adjust brightness: {e}"
