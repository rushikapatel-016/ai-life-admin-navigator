import json

from database import get_connection


def insert_collected_opportunity(opportunity: dict) -> bool:
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO opportunities (
                id,
                title,
                provider,
                category,
                description,
                location,
                deadline,
                source_url,
                eligibility_criteria,
                funding_amount,
                verification_status,
                is_demo
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                opportunity["id"],
                opportunity["title"],
                opportunity["provider"],
                opportunity["category"],
                opportunity["description"],
                opportunity.get("location"),
                opportunity.get("deadline"),
                str(opportunity.get("source_url"))
                if opportunity.get("source_url")
                else None,
                json.dumps(
                    opportunity.get("eligibility_criteria", [])
                ),
                opportunity.get("funding_amount"),
                "needs_review",
                0,
            ),
        )

        connection.commit()
        return True

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()