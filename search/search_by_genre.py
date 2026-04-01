from ui_style import RED, WHITE, GRAY, BOLD, RESET, header, line
import pymysql
from pymysql.cursors import DictCursor

from final_project.log import log_search
from mysql_connector import config
from pagination import get_pages


# search films by genres and years

def get_film_by_genre():
    with pymysql.connect(**config) as connection:
        with connection.cursor() as cursor:

            # page limit
            limit = 10

            while True:
                cursor.execute("""
                    SELECT 
                        c.category_id,
                        c.name AS genre,
                        MIN(f.release_year) AS min_year,
                        MAX(f.release_year) AS max_year
                    FROM category c
                    JOIN film_category fc ON c.category_id = fc.category_id
                    JOIN film f ON f.film_id = fc.film_id
                    GROUP BY c.category_id, c.name
                    ORDER BY c.category_id;
                """)


                genres = cursor.fetchall()

                names_genres = [g['genre'].lower() for g in genres]

                # call ui function
                header("CHOOSE GENRE", "🎞️")

                # show all genres with years
                for g in genres:
                    print(
                        f"{WHITE}{g['category_id']}. 🎬 {BOLD}{g['genre']}{RESET} "
                        f"{GRAY}({g['min_year']}–{g['max_year']}){RESET}"
                    )

                # call ui underline function
                line()

                # user input with genres
                cmd = input(f"{RED}{BOLD}Enter genre name (or 'back'):{RESET} ").strip().lower()

                # if user 'back' selected
                if cmd == 'back':
                    return

                if cmd not in names_genres:
                    print(f"{RED}Invalid genre.{RESET}")
                    continue

                selected = next(g for g in genres if g["genre"].lower() == cmd)

                # user input with years

                print()
                year_input = input(
                    f"{RED}{BOLD}Enter year or range{RESET} "
                    f"{GRAY}(e.g. 1995 or 1990-2025):{RESET} "
                ).strip()

                # if empty → use full range
                if year_input == "":
                    year_input = f"{selected['min_year']}-{selected['max_year']}"
                    log_search("genre", {"genre": cmd, "year_range": year_input})

                # removing spaces
                clean = year_input.strip()


                # Detect range: "-" or space
                if "-" in clean:
                    parts = clean.split("-")
                elif " " in clean:
                    parts = clean.split()
                else:
                    parts = None

                # if years have range
                if parts:
                    if len(parts) != 2 or not parts[0].isdigit() or not parts[1].isdigit():
                        print(f"{RED}Invalid range format!{RESET}")
                        continue

                    start_year = int(parts[0])
                    end_year = int(parts[1])

                    log_search("genre", {"genre": cmd, "year_range": f"{start_year}-{end_year}"})

                    if start_year > end_year:
                        print(f"{RED}Start year cannot be greater than end year!{RESET}")
                        continue

                # if years single
                else:
                    log_search("genre", {"genre": cmd, "year_range": f"{year_input}"})
                    if not clean.isdigit():
                        print(f"{RED}Invalid year format!{RESET}")
                        continue

                    start_year = end_year = int(clean)


                # years range limit check
                if start_year < selected["min_year"] or end_year > selected["max_year"]:
                    print(
                        f"{RED}❌ Years must be between "
                        f"{selected['min_year']} and {selected['max_year']}{RESET}"
                    )
                    continue

                offset = 0

                while True:
                    cursor.execute("""
                        SELECT 
                            f.film_id,
                            f.title,
                            f.release_year,
                            c.name
                        FROM category AS c
                        JOIN film_category AS fc ON c.category_id = fc.category_id
                        JOIN film AS f ON f.film_id = fc.film_id
                        WHERE c.name = %s
                            AND f.release_year BETWEEN %s AND %s
                        LIMIT %s OFFSET %s;
                    """, (cmd, start_year, end_year, limit, offset))

                    films = cursor.fetchall()

                    cursor.execute("""
                        SELECT COUNT(*) AS total
                        FROM category AS c
                        JOIN film_category AS fc ON c.category_id = fc.category_id
                        JOIN film AS f ON f.film_id = fc.film_id
                        WHERE c.name = %s
                            AND f.release_year BETWEEN %s AND %s;
                    """, (cmd, start_year, end_year))

                    # total documents
                    total = cursor.fetchone()['total']

                    # call ui function

                    if start_year == end_year:
                        header(f"FILMS — {cmd.upper()} ({start_year})", "🎬")
                    else:
                        header(f"FILMS — {cmd.upper()} ({start_year}–{end_year})", "🎬")

                    for index, film in enumerate(films, 1):
                        print(
                            f"{WHITE}{offset + index}. 🎥 {BOLD}{film['title']}{RESET}"
                            f"  {GRAY}({film['release_year']}){RESET}"
                        )
                    # call ui underline function
                    line()

                    print(
                        f"{WHITE}Page: {offset//limit + 1} / {(total-1)//limit + 1}{RESET}"
                    )
                    print()
                    # call pagination function
                    new_offset = get_pages(offset, limit, total)

                    # if user put 'back'
                    if new_offset is None:
                        return

                    offset = new_offset

