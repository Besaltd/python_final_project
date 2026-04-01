from ui_style import RED, WHITE, GRAY, BOLD, RESET, header, line
from pymongo import MongoClient
from datetime import datetime
from mongodb_connector import db, collection
from pagination import get_pages



# logging function
def log_search(search_type: str, params: dict):

    if search_type == "keyword":
        filter_key = {"keyword": params["keyword"]}

    elif search_type == "genre":
        filter_key = {"genre": params["genre"]}

    else:
        raise ValueError("Unknown search_type")

    collection.update_one(
        filter_key,
        {
            "$inc": {"count": 1},
            "$set": {
                "timestamp": datetime.now().isoformat(),
                "search_type": search_type,
                "params": params,
            }
        },
        upsert=True
    )

# show logging results
def show_top(page_size=10):
    offset = 0

    while True:
        results = list(
            collection.find()
            .sort("count", -1)
            .skip(offset)
            .limit(page_size)
        )

        # call ui function
        header("TOP SEARCHES", "🔥")

        for order, doc in enumerate(results, 1):

            search_type = doc.get("search_type", "").upper()
            key = doc.get("keyword") or doc.get("genre")
            count = doc.get("count", 0)
            year_range = doc.get("params", {}).get("year_range")
            icon = "🎯" if search_type == "KEYWORD" else "🎬"

            if year_range:
                print(f"{WHITE}{order}. {icon} {BOLD}{search_type:<8}{RESET} — '{key}' {GRAY}{year_range}  {RED}{count}×{RESET}")
            else:
                print(f"{WHITE}{order}. {icon} {BOLD}{search_type:<8}{RESET} — '{key}'  {RED}{count}×{RESET}")

        # pagination
        total_docs = collection.count_documents({})
        total_pages = (total_docs - 1) // page_size + 1
        current_page = offset // page_size + 1

        # call ui underline function
        line()

        print(f"{WHITE}Page: {current_page} / {total_pages}{RESET}")

        new_offset = get_pages(offset, page_size, total_docs)

        # if user 'back' selected
        if new_offset is None:
            return

        offset = new_offset

# show the 5 most recent by date
def show_top_date(page_size=5):
    while True:
        result = (
            collection.find()
            .sort("timestamp", -1)
            .limit(page_size)
        )

        # call ui function
        header("RECENT SEARCHES", "🕒")

        for order, doc in enumerate(result, 1):

            ts = doc.get("timestamp")
            dt = datetime.fromisoformat(ts)
            pretty_time = dt.strftime("%d-%m-%Y  %H:%M:%S")
            key = doc.get("keyword") or doc.get("genre")
            year_range = doc.get("params", {}).get("year_range")

            print(f"{WHITE}{order}. 📌 {BOLD}{pretty_time}{RESET}")


            if year_range:
                print(f"    🎬 {WHITE}query:{RESET} {key}")
                print(f"    📅 {WHITE}years:{RESET} {year_range}\n")
            else:
                print(f"    🎬 {WHITE}query:{RESET} {key}\n")


        # user input
        cmd = input(f"{RED}{BOLD}Enter 'back' to return: {RESET}")

        if cmd.lower() == 'back':
            return

