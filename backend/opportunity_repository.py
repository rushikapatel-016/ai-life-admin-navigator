
import sqlite3

from database import get_connection


def initialize_opportunity_table():
    connection = get_connection()

    try:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS opportunities (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                provider TEXT NOT NULL,
                category TEXT NOT NULL,
                description TEXT NOT NULL,
                location TEXT,
                deadline TEXT,
                source_url TEXT,
                eligibility_criteria TEXT NOT NULL DEFAULT '[]',
                funding_amount TEXT,
                verification_status TEXT NOT NULL DEFAULT 'needs_review',
                is_demo INTEGER NOT NULL DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        connection.commit()

    finally:
        connection.close()
