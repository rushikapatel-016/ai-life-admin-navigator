
import json
import sqlite3

from fastapi import APIRouter, HTTPException, Query

from database import get_connection
from opportunity_models import Opportunity


router = APIRouter(
    prefix="/opportunities",
    tags=["Opportunities"],
)


@router.get("/")
def get_opportunities(
    category: str | None = Query(default=None),
    search: str | None = Query(default=None),
):
    connection = get_connection()

    try:
        query = "SELECT * FROM opportunities WHERE 1=1"
        parameters = []

        if category:
            query += " AND category = ?"
            parameters.append(category)

        if search:
            query += " AND (title LIKE ? OR provider LIKE ?)"
            search_term = f"%{search}%"
            parameters.extend([search_term, search_term])

        query += " ORDER BY deadline ASC"

        rows = connection.execute(
            query,
            parameters,
        ).fetchall()

        results = []

        for row in rows:
            opportunity = dict(row)

            opportunity["eligibility_criteria"] = json.loads(
                opportunity["eligibility_criteria"]
            )

            opportunity["is_demo"] = bool(
                opportunity["is_demo"]
            )

            results.append(opportunity)

        return {
            "total": len(results),
            "opportunities": results,
        }

    finally:
        connection.close()


@router.post("/", response_model=Opportunity)
def create_opportunity(opportunity: Opportunity):
    data = opportunity.model_dump(mode="json")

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
                data["id"],
                data["title"],
                data["provider"],
                data["category"],
                data["description"],
                data["location"],
                data["deadline"],
                data["source_url"],
                json.dumps(data["eligibility_criteria"]),
                data["funding_amount"],
                data["verification_status"],
                int(data["is_demo"]),
            ),
        )

        connection.commit()

        return data

    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="An opportunity with this ID already exists.",
        )

    finally:
        connection.close()
