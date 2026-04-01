from mysql_connector import config
import pymysql
from pymysql.cursors import DictCursor
from log import log_search
from ui_style import RED, WHITE, GRAY, BOLD, RESET, header, line
from pagination import get_pages

# search by movie title
def get_film_by_keyword():

    # maximum number of movies per page
    limit = 10

    with pymysql.connect(**config) as connection:
        with connection.cursor() as cursor:

            while True:

                # call ui function
                header("SEARCH BY KEYWORD", "🔍")

                # user input
                word = input(f"{RED}{BOLD}Enter keyword:{RESET} ").strip()

                if not word:
                    print(f"{RED}Empty input.{RESET}")
                    return

                offset = 0

                while True:

                    # database query by title

                    cursor.execute("""
                        SELECT film_id, title, release_year
                        FROM film 
                        WHERE title LIKE %s 
                        LIMIT %s OFFSET %s;
                    """, (f"%{word}%", limit, offset))

                    films = cursor.fetchall()

                    if not films:
                        print(f"\n{GRAY}No results found.{RESET}")
                        return

                    # films quantity
                    cursor.execute("""
                        SELECT COUNT(*) as total 
                        FROM film 
                        WHERE title LIKE %s;
                    """, (f"%{word}%",))

                    # total films from database
                    total = cursor.fetchone()['total']

                    # call logging function
                    log_search("keyword", {"keyword": word})

                    # call ui function
                    header(f"RESULTS FOR '{word}'", "🎥")

                    # show result with orders
                    for index, film in enumerate(films, 1):
                        print(
                            f"{WHITE}{offset + index}. 🎬 {BOLD}{film['title']}{RESET} {GRAY}{film['release_year']}"
                        )

                    # call ui function / underline
                    line()

                    # pagination
                    print(
                        f"{WHITE}Page: {offset // limit + 1} / {(total - 1) // limit + 1}{RESET}\n"
                    )

                    # call pagination function
                    new_offset = get_pages(offset, limit, total)

                    # if the user has selected 'back'
                    if new_offset is None:
                        return

                    offset = new_offset
