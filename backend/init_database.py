
from opportunity_repository import initialize_opportunity_table


def initialize_database():
    initialize_opportunity_table()
    print("Opportunity database initialized successfully.")


if __name__ == "__main__":
    initialize_database()
