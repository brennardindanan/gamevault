import sqlite3
from typing import Iterable, Sequence

DB_PATH = "gamevault.db"
DEFAULT_USER_ID = 1


def connect_db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def print_header(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


def print_table(headers: Sequence[str], rows: Iterable[Sequence]) -> None:
    rows = list(rows)
    if not rows:
        print("No results found.")
        return

    widths = [len(h) for h in headers]
    for row in rows:
        for i, value in enumerate(row):
            widths[i] = max(widths[i], len(str(value if value is not None else "")))

    sep = "-+-".join("-" * w for w in widths)
    header_line = " | ".join(str(h).ljust(widths[i]) for i, h in enumerate(headers))

    print(header_line)
    print(sep)
    for row in rows:
        print(" | ".join(str(value if value is not None else "").ljust(widths[i]) for i, value in enumerate(row)))


def list_library_games(conn: sqlite3.Connection, user_id: int) -> None:
    print_header("All Games In Library")

    sql = """
    SELECT g.GameID,
           g.Title,
           ug.RelationshipType,
           ug.Status,
           ug.HoursPlayed,
           ug.UserRating
    FROM USERGAME ug
    JOIN GAME g ON g.GameID = ug.GameID
    WHERE ug.UserID = ?
    ORDER BY g.Title;
    """

    rows = conn.execute(sql, (user_id,)).fetchall()
    print_table(
        ["GameID", "Title", "Relationship", "Status", "Hours", "Rating"],
        [
            (
                row["GameID"],
                row["Title"],
                row["RelationshipType"],
                row["Status"],
                f"{row['HoursPlayed']:.1f}",
                row["UserRating"] if row["UserRating"] is not None else "-",
            )
            for row in rows
        ],
    )


def show_owned_pc_coop_games(conn: sqlite3.Connection, user_id: int) -> None:
    print_header("Owned PC Co-op Games")

    sql = """
    SELECT DISTINCT g.GameID,
           g.Title,
           ug.Status,
           ug.HoursPlayed,
           ug.UserRating
    FROM USERGAME ug
    JOIN GAME g ON g.GameID = ug.GameID
    JOIN GAMEPLATFORM gp ON gp.GameID = g.GameID
    JOIN PLATFORM p ON p.PlatformID = gp.PlatformID
    JOIN GAMETAG gt ON gt.GameID = g.GameID
    JOIN TAG t ON t.TagID = gt.TagID
    WHERE ug.UserID = ?
      AND ug.RelationshipType = 'Owned'
      AND p.PlatformName = 'PC'
      AND t.TagName = 'Co-op'
    ORDER BY g.Title;
    """

    rows = conn.execute(sql, (user_id,)).fetchall()
    print_table(
        ["GameID", "Title", "Status", "Hours", "Rating"],
        [
            (
                row["GameID"],
                row["Title"],
                row["Status"],
                f"{row['HoursPlayed']:.1f}",
                row["UserRating"] if row["UserRating"] is not None else "-",
            )
            for row in rows
        ],
    )


def show_wishlist_by_genre(conn: sqlite3.Connection, user_id: int) -> None:
    print_header("Wishlist Games By Genre")

    sql = """
    SELECT ge.GenreName,
           g.GameID,
           g.Title,
           ug.DateAdded
    FROM USERGAME ug
    JOIN GAME g ON g.GameID = ug.GameID
    JOIN GAMEGENRE gg ON gg.GameID = g.GameID
    JOIN GENRE ge ON ge.GenreID = gg.GenreID
    WHERE ug.UserID = ?
      AND ug.RelationshipType = 'Wishlist'
    ORDER BY ge.GenreName, g.Title;
    """

    rows = conn.execute(sql, (user_id,)).fetchall()
    print_table(
        ["Genre", "GameID", "Title", "Date Added"],
        [(row["GenreName"], row["GameID"], row["Title"], row["DateAdded"]) for row in rows],
    )


def show_top_rated_games(conn: sqlite3.Connection, user_id: int) -> None:
    print_header("Top-Rated Games In Library")

    sql = """
    SELECT g.GameID,
           g.Title,
           ug.UserRating,
           ug.HoursPlayed,
           ug.Status
    FROM USERGAME ug
    JOIN GAME g ON g.GameID = ug.GameID
    WHERE ug.UserID = ?
      AND ug.RelationshipType = 'Owned'
      AND ug.UserRating IS NOT NULL
    ORDER BY ug.UserRating DESC, ug.HoursPlayed DESC, g.Title ASC;
    """

    rows = conn.execute(sql, (user_id,)).fetchall()
    print_table(
        ["GameID", "Title", "Rating", "Hours", "Status"],
        [
            (
                row["GameID"],
                row["Title"],
                row["UserRating"],
                f"{row['HoursPlayed']:.1f}",
                row["Status"],
            )
            for row in rows
        ],
    )


def search_games_by_title(conn: sqlite3.Connection) -> list[int]:
    print_header("Search Games By Title")
    keyword = input("Enter title keyword: ").strip()

    if not keyword:
        print("Search cancelled: empty keyword.")
        return []

    sql = """
    SELECT GameID, Title, ReleaseDate, AgeRating
    FROM GAME
    WHERE Title LIKE ?
    ORDER BY Title;
    """

    pattern = f"%{keyword}%"
    rows = conn.execute(sql, (pattern,)).fetchall()

    print_table(
        ["GameID", "Title", "Release Date", "Age Rating"],
        [(row["GameID"], row["Title"], row["ReleaseDate"], row["AgeRating"]) for row in rows],
    )

    return [row["GameID"] for row in rows]


def show_game_details(conn: sqlite3.Connection, user_id: int, game_id: int) -> None:
    print_header(f"Game Details (GameID: {game_id})")

    game_sql = """
    SELECT g.GameID, g.Title, g.ReleaseDate, g.AgeRating, g.Description
    FROM GAME g
    WHERE g.GameID = ?;
    """
    game = conn.execute(game_sql, (game_id,)).fetchone()
    if game is None:
        print("Game not found.")
        return

    print(f"Title       : {game['Title']}")
    print(f"ReleaseDate : {game['ReleaseDate']}")
    print(f"AgeRating   : {game['AgeRating']}")
    print(f"Description : {game['Description']}")

    platform_sql = """
    SELECT p.PlatformName, gp.Storefront, gp.PlatformReleaseDate
    FROM GAMEPLATFORM gp
    JOIN PLATFORM p ON p.PlatformID = gp.PlatformID
    WHERE gp.GameID = ?
    ORDER BY p.PlatformName;
    """
    platform_rows = conn.execute(platform_sql, (game_id,)).fetchall()
    print("\nPlatforms:")
    print_table(
        ["Platform", "Storefront", "Release"],
        [(r["PlatformName"], r["Storefront"], r["PlatformReleaseDate"]) for r in platform_rows],
    )

    genre_sql = """
    SELECT ge.GenreName
    FROM GAMEGENRE gg
    JOIN GENRE ge ON ge.GenreID = gg.GenreID
    WHERE gg.GameID = ?
    ORDER BY ge.GenreName;
    """
    genre_rows = conn.execute(genre_sql, (game_id,)).fetchall()
    print("\nGenres:")
    print_table(["Genre"], [(r["GenreName"],) for r in genre_rows])

    tag_sql = """
    SELECT t.TagName
    FROM GAMETAG gt
    JOIN TAG t ON t.TagID = gt.TagID
    WHERE gt.GameID = ?
    ORDER BY t.TagName;
    """
    tag_rows = conn.execute(tag_sql, (game_id,)).fetchall()
    print("\nTags:")
    print_table(["Tag"], [(r["TagName"],) for r in tag_rows])

    studio_sql = """
    SELECT s.StudioName, gs.Role
    FROM GAMESTUDIO gs
    JOIN STUDIO s ON s.StudioID = gs.StudioID
    WHERE gs.GameID = ?
    ORDER BY s.StudioName;
    """
    studio_rows = conn.execute(studio_sql, (game_id,)).fetchall()
    print("\nStudios:")
    print_table(["Studio", "Role"], [(r["StudioName"], r["Role"]) for r in studio_rows])

    user_sql = """
    SELECT RelationshipType, Status, HoursPlayed, UserRating, UserReview, DateAdded
    FROM USERGAME
    WHERE UserID = ? AND GameID = ?;
    """
    user_row = conn.execute(user_sql, (user_id, game_id)).fetchone()
    print("\nYour Library Entry:")
    if user_row is None:
        print("No user-specific record found for this game.")
    else:
        print_table(
            ["Relationship", "Status", "Hours", "Rating", "Review", "Date Added"],
            [
                (
                    user_row["RelationshipType"],
                    user_row["Status"],
                    f"{user_row['HoursPlayed']:.1f}",
                    user_row["UserRating"] if user_row["UserRating"] is not None else "-",
                    user_row["UserReview"] if user_row["UserReview"] else "-",
                    user_row["DateAdded"],
                )
            ],
        )


def prompt_game_details(conn: sqlite3.Connection, user_id: int, valid_ids: list[int] | None = None) -> None:
    raw = input("Enter GameID to view details: ").strip()
    if not raw.isdigit():
        print("Invalid GameID.")
        return

    game_id = int(raw)
    if valid_ids is not None and valid_ids and game_id not in valid_ids:
        print("Selected GameID is not in the current result set.")
        return

    show_game_details(conn, user_id, game_id)


def print_menu() -> None:
    print_header("GameVault CLI - Video Game Library and Discovery")
    print("1. View all games in library")
    print("2. Show all owned PC co-op games")
    print("3. Show wishlist games by genre")
    print("4. Show top-rated games in library")
    print("5. Search games by title keyword")
    print("6. View details for one selected game")
    print("7. Exit")


def main() -> None:
    conn = connect_db()
    user_id = DEFAULT_USER_ID

    try:
        while True:
            print_menu()
            choice = input("Choose an option (1-7): ").strip()

            if choice == "1":
                list_library_games(conn, user_id)
            elif choice == "2":
                show_owned_pc_coop_games(conn, user_id)
            elif choice == "3":
                show_wishlist_by_genre(conn, user_id)
            elif choice == "4":
                show_top_rated_games(conn, user_id)
            elif choice == "5":
                ids = search_games_by_title(conn)
                if ids:
                    follow_up = input("View details for one of these results? (y/n): ").strip().lower()
                    if follow_up == "y":
                        prompt_game_details(conn, user_id, ids)
            elif choice == "6":
                prompt_game_details(conn, user_id)
            elif choice == "7":
                print("Exiting GameVault CLI.")
                break
            else:
                print("Invalid option. Please choose a number from 1 to 7.")

            input("\nPress Enter to continue...")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
