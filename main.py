from ui_style import RED, WHITE, GRAY, BOLD, RESET, header, line
from search.search_by_keyword import get_film_by_keyword
from search.search_by_genre import get_film_by_genre
from log import show_top, show_top_date


# main app menu
def show_menu():
    while True:
        # call ui function
        header("FILM APP", "📺")

        print(f"{WHITE}{BOLD}  1.{RESET} 🔍 Search by keyword")
        print(f"{WHITE}{BOLD}  2.{RESET} 🎞️ Search by genre and years")
        print(f"{WHITE}{BOLD}  3.{RESET} 📊 Show popular searches")
        print(f"{WHITE}{BOLD}  4.{RESET} 🕒 Show recent searches")
        print(f"{WHITE}{BOLD}  0.{RESET} 🚪 Exit")

        # call ui underline function
        line()

        # user input
        choice = input(f"{RED}{BOLD}Choose option:{RESET} ").strip()

        if choice == '1':
            # Search by keyword
            get_film_by_keyword()

        elif choice == '2':
            # Search by genre and years
            get_film_by_genre()

        elif choice == '3':
            # Show popular searches
            show_top()

        elif choice == '4':
            # Show recent searches
            show_top_date()

        # quit from programm
        elif choice == '0':
            print(f"\n{GRAY}Exiting...{RESET}")
            return

        # if the user selects an incorrect
        else:
            print(f"{RED}Invalid choice. Try again.{RESET}")


show_menu()