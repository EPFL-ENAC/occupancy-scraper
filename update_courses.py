import logging
from datetime import datetime

import fire
from dotenv import load_dotenv

from db_utils import init_and_connect
from settings import Settings
from utils import (
    add_teachers_to_courses,
    create_courses,
    create_new_semester,
    create_planned_in,
    create_studyplans,
    create_teachers,
    create_units,
    filter_duplicates_courses,
    parse_all_courses,
)

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Connect to MongoDB


def main() -> None:
    settings = Settings()
    db = init_and_connect(settings)

    # Parse all courses from edu.epfl.ch
    logger.info("Parsing all courses...")
    courses = parse_all_courses()

    # Filter duplicates
    logger.info("Filtering duplicates...")
    unique_courses = filter_duplicates_courses(courses)

    # Create courses in DB
    logger.info("Creating courses...")
    create_courses(db, unique_courses)

    # Create teachers in DB
    logger.info("Creating teachers...")
    create_teachers(db, unique_courses)

    # Assign teachers to courses
    logger.info("Assigning teachers to courses...")
    add_teachers_to_courses(db, unique_courses)

    # Create semesters

    # Fall 2024-2025
    # skip_dates = [
    #     datetime(2024, 9, 16),
    #     datetime(2024, 10, 21),
    #     datetime(2024, 10, 22),
    #     datetime(2024, 10, 23),
    #     datetime(2024, 10, 24),
    #     datetime(2024, 10, 25),
    #     datetime(2025, 4, 18),
    #     datetime(2025, 4, 21),
    #     datetime(2025, 4, 22),
    #     datetime(2025, 4, 23),
    #     datetime(2025, 4, 24),
    #     datetime(2025, 4, 25),
    #     datetime(2025, 5, 29),
    # ]

    # utils.create_new_semester(db,
    #     name="Semestre d'automne 2024-2025",
    #     start_date=datetime(2024, 9, 9),
    #     end_date=datetime(2024, 12, 22),
    #     skip_dates=skip_dates,
    #     type="fall",
    #     available=True
    # )

    # utils.create_new_semester(db,
    #     name="2024-2025",
    #     start_date=datetime(2024, 9, 9),
    #     end_date=datetime(2025, 6, 1),
    #     skip_dates=skip_dates,
    #     type="year",
    #     available=True
    # )

    skip_dates = [
        datetime(2025, 9, 22),
        datetime(2025, 10, 20),
        datetime(2025, 10, 21),
        datetime(2025, 10, 22),
        datetime(2025, 10, 23),
        datetime(2025, 10, 24),
        datetime(2026, 4, 6),
        datetime(2026, 4, 7),
        datetime(2026, 4, 8),
        datetime(2026, 4, 9),
        datetime(2026, 4, 10),
        datetime(2026, 5, 14),
        datetime(2026, 5, 25),
    ]

    # Fall 2025-2026
    logger.info("Creating semesters...")
    create_new_semester(
        db,
        name="Semestre d'automne 2025-2026",
        start_date=datetime(2025, 9, 8),
        end_date=datetime(2025, 12, 21),
        skip_dates=skip_dates,
        type="fall",
        available=True,
    )
    # Spring 2025-2026
    create_new_semester(
        db,
        name="Semestre de printemps 2025-2026",
        start_date=datetime(2026, 2, 16),
        end_date=datetime(2026, 5, 31),
        skip_dates=skip_dates,
        type="spring",
        available=True,
    )
    # Year 2025-2026
    create_new_semester(
        db,
        name="2025-2026",
        start_date=datetime(2025, 9, 8),
        end_date=datetime(2026, 5, 31),
        skip_dates=skip_dates,
        type="year",
        available=True,
    )

    # 2026-2027: Jeûne fédéral 21.09.2026, autumn break 19-23.10.2026,
    # Easter 26.03/29.03.2027 + break until 04.04.2027, Ascension 06.05.2027,
    # Pentecôte 17.05.2027 (EPFL academic calendar)
    skip_dates = [
        datetime(2026, 9, 21),
        datetime(2026, 10, 19),
        datetime(2026, 10, 20),
        datetime(2026, 10, 21),
        datetime(2026, 10, 22),
        datetime(2026, 10, 23),
        datetime(2027, 3, 26),
        datetime(2027, 3, 29),
        datetime(2027, 3, 30),
        datetime(2027, 3, 31),
        datetime(2027, 4, 1),
        datetime(2027, 4, 2),
        datetime(2027, 5, 6),
        datetime(2027, 5, 17),
    ]

    # Fall 2026-2027
    create_new_semester(
        db,
        name="Semestre d'automne 2026-2027",
        start_date=datetime(2026, 9, 7),
        end_date=datetime(2026, 12, 20),
        skip_dates=skip_dates,
        type="fall",
        available=True,
    )
    # Spring 2026-2027
    create_new_semester(
        db,
        name="Semestre de printemps 2026-2027",
        start_date=datetime(2027, 2, 22),
        end_date=datetime(2027, 6, 6),
        skip_dates=skip_dates,
        type="spring",
        available=True,
    )
    # Year 2026-2027
    create_new_semester(
        db,
        name="2026-2027",
        start_date=datetime(2026, 9, 7),
        end_date=datetime(2027, 6, 6),
        skip_dates=skip_dates,
        type="year",
        available=True,
    )
    # Create units
    logger.info("Creating units...")
    create_units(db, unique_courses)

    # Create study plans
    logger.info("Creating study plans...")
    create_studyplans(db, unique_courses)

    # Create planned in (courses in study plans)
    logger.info("Creating planned in...")
    create_planned_in(db, unique_courses)

    logger.info("=== Done ===")


if __name__ == "__main__":
    fire.Fire(main)
