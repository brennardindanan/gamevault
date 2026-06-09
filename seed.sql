PRAGMA foreign_keys = ON;

INSERT INTO USER (UserID, Username, Email, CreatedAt) VALUES
(1, 'brennard', 'brennard@example.com', '2026-03-01'),
(2, 'guest', 'guest@example.com', '2026-03-15');

INSERT INTO GAME (GameID, Title, ReleaseDate, Description, AgeRating) VALUES
(1, 'Helldivers 2', '2024-02-08', 'Co-op shooter where squads spread managed democracy across hostile planets.', 'M'),
(2, 'Stardew Valley', '2016-02-26', 'Relaxed farming RPG with co-op support and deep progression.', 'E10+'),
(3, 'Hades', '2020-09-17', 'Fast-paced roguelike dungeon crawler rooted in Greek mythology.', 'T'),
(4, 'Baldur''s Gate 3', '2023-08-03', 'Party-based CRPG with branching narrative and tactical combat.', 'M'),
(5, 'Forza Horizon 5', '2021-11-09', 'Open-world racing game set in Mexico with online events.', 'E'),
(6, 'Sea of Thieves', '2018-03-20', 'Shared-world pirate adventure built around cooperative crews.', 'T'),
(7, 'Hollow Knight', '2017-02-24', 'Hand-drawn metroidvania featuring tight combat and exploration.', 'E10+'),
(8, 'Portal 2', '2011-04-19', 'Puzzle platformer with iconic writing and two-player co-op mode.', 'E10+'),
(9, 'Elden Ring', '2022-02-25', 'Open-world action RPG with challenging bosses and build variety.', 'M'),
(10, 'It Takes Two', '2021-03-26', 'Narrative-driven co-op adventure designed for two players.', 'T'),
(11, 'Slay the Spire', '2019-01-23', 'Deckbuilding roguelike with strategic card-based combat.', 'E10+'),
(12, 'Overcooked! 2', '2018-08-07', 'Chaotic co-op cooking game focused on timing and teamwork.', 'E');

INSERT INTO PLATFORM (PlatformID, PlatformName) VALUES
(1, 'PC'),
(2, 'PlayStation 5'),
(3, 'Xbox Series X|S'),
(4, 'Nintendo Switch'),
(5, 'Steam Deck');

INSERT INTO GENRE (GenreID, GenreName) VALUES
(1, 'Action'),
(2, 'RPG'),
(3, 'Racing'),
(4, 'Simulation'),
(5, 'Puzzle'),
(6, 'Adventure'),
(7, 'Roguelike');

INSERT INTO STUDIO (StudioID, StudioName) VALUES
(1, 'Arrowhead Game Studios'),
(2, 'ConcernedApe'),
(3, 'Larian Studios'),
(4, 'FromSoftware'),
(5, 'Team17'),
(6, 'Valve');

INSERT INTO TAG (TagID, TagName) VALUES
(1, 'Co-op'),
(2, 'Single-player'),
(3, 'Open World'),
(4, 'Story Rich'),
(5, 'Multiplayer'),
(6, 'Indie');

INSERT INTO USERGAME (UserID, GameID, RelationshipType, Status, HoursPlayed, UserRating, UserReview, DateAdded) VALUES
(1, 1, 'Owned', 'Playing', 42.5, 9, 'Best with friends.', '2026-03-02'),
(1, 2, 'Owned', 'Completed', 120.0, 10, 'Super relaxing and endless.', '2026-03-02'),
(1, 3, 'Owned', 'Completed', 60.0, 9, 'Excellent combat loop.', '2026-03-03'),
(1, 4, 'Wishlist', 'Unplayed', 0, NULL, NULL, '2026-03-05'),
(1, 5, 'Owned', 'Playing', 28.0, 8, 'Great driving feel.', '2026-03-06'),
(1, 6, 'Owned', 'Dropped', 12.0, 6, 'Fun but repetitive solo.', '2026-03-06'),
(1, 7, 'Owned', 'Completed', 34.0, 9, 'Fantastic atmosphere.', '2026-03-07'),
(1, 8, 'Owned', 'Completed', 15.0, 10, 'One of my all-time favorites.', '2026-03-07'),
(1, 9, 'Wishlist', 'Unplayed', 0, NULL, NULL, '2026-03-08'),
(1, 10, 'Owned', 'Completed', 18.0, 8, 'Great co-op design.', '2026-03-09'),
(1, 11, 'Wishlist', 'Unplayed', 0, NULL, NULL, '2026-03-10'),
(1, 12, 'Owned', 'Playing', 9.0, 7, 'Hilarious chaos.', '2026-03-11'),
(2, 2, 'Owned', 'Playing', 12.0, 8, 'Nice chill game.', '2026-03-20'),
(2, 9, 'Owned', 'Playing', 40.0, 9, 'Tough but rewarding.', '2026-03-20');

INSERT INTO GAMEPLATFORM (GameID, PlatformID, Storefront, PlatformReleaseDate) VALUES
(1, 1, 'Steam', '2024-02-08'), (1, 2, 'PlayStation Store', '2024-02-08'),
(2, 1, 'Steam', '2016-02-26'), (2, 4, 'Nintendo eShop', '2017-10-05'),
(3, 1, 'Steam', '2020-09-17'), (3, 4, 'Nintendo eShop', '2020-09-17'),
(4, 1, 'Steam', '2023-08-03'), (4, 2, 'PlayStation Store', '2023-09-06'), (4, 3, 'Microsoft Store', '2023-12-08'),
(5, 1, 'Steam', '2021-11-09'), (5, 3, 'Microsoft Store', '2021-11-09'),
(6, 1, 'Steam', '2018-03-20'), (6, 3, 'Microsoft Store', '2018-03-20'),
(7, 1, 'Steam', '2017-02-24'), (7, 4, 'Nintendo eShop', '2018-06-12'),
(8, 1, 'Steam', '2011-04-19'), (8, 3, 'Microsoft Store', '2011-10-13'),
(9, 1, 'Steam', '2022-02-25'), (9, 2, 'PlayStation Store', '2022-02-25'), (9, 3, 'Microsoft Store', '2022-02-25'),
(10, 1, 'Steam', '2021-03-26'), (10, 2, 'PlayStation Store', '2021-03-26'), (10, 3, 'Microsoft Store', '2021-03-26'),
(11, 1, 'Steam', '2019-01-23'), (11, 4, 'Nintendo eShop', '2019-06-06'),
(12, 1, 'Steam', '2018-08-07'), (12, 2, 'PlayStation Store', '2018-08-07'), (12, 3, 'Microsoft Store', '2018-08-07'), (12, 4, 'Nintendo eShop', '2018-08-07');

INSERT INTO GAMEGENRE (GameID, GenreID) VALUES
(1, 1), (1, 6),
(2, 4), (2, 2),
(3, 1), (3, 7),
(4, 2), (4, 6),
(5, 3),
(6, 6), (6, 1),
(7, 1), (7, 6),
(8, 5),
(9, 2), (9, 1),
(10, 6),
(11, 7),
(12, 5), (12, 6);

INSERT INTO GAMESTUDIO (GameID, StudioID, Role) VALUES
(1, 1, 'Developer'),
(2, 2, 'Developer'),
(3, 6, 'Publisher'),
(4, 3, 'Developer'),
(5, 5, 'Publisher'),
(6, 5, 'Publisher'),
(8, 6, 'Developer'),
(9, 4, 'Developer'),
(10, 5, 'Publisher'),
(12, 5, 'Publisher');

INSERT INTO GAMETAG (GameID, TagID) VALUES
(1, 1), (1, 5),
(2, 1), (2, 2), (2, 6),
(3, 2),
(4, 1), (4, 4),
(5, 5), (5, 3),
(6, 1), (6, 5),
(7, 2), (7, 6),
(8, 1), (8, 2), (8, 5),
(9, 2), (9, 3),
(10, 1), (10, 4),
(11, 2), (11, 6),
(12, 1), (12, 5);
