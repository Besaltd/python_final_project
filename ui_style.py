 # UI

RED = "\033[91m"
WHITE = "\033[97m"
GRAY = "\033[37m"
BOLD = "\033[1m"
RESET = "\033[0m"

def header(title, icon="🎬"):
    full = f"{title} {icon}"
    print("\n" + GRAY + "═" * 60 + RESET)
    print(f"{RED}{BOLD}{full.center(50)}{RESET}")
    print(GRAY + "═" * 60 + RESET)

def line():
    print(GRAY + "─" * 60 + RESET)

