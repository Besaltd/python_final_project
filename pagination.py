from ui_style import RED, WHITE, GRAY, BOLD, RESET, header, line

# pagination function
def get_pages(offset, limit, total):
    while True:

        # user input
        user = input(f"{RED}{BOLD}'+' next | '-' prev | 'back': {RESET}").strip().lower()

        # if the user has selected 'back'
        if user == 'back':
            return None

        # next page
        if user == '+':
            if offset + limit < total:
                 return offset + limit
            print(f"{GRAY}Already on last page.{RESET}")
            return offset


        # previous page
        if user == '-':
            if offset >= limit:
                return offset - limit
            print(f"{GRAY}Already on first page.{RESET}")
            return offset

