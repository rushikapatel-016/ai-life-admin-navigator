
from opportunity_repository import initialize_opportunity_table
from student_repository import initialize_student_table


def initialize_database():
    initialize_opportunity_table()
    initialize_student_table()

    print("Opportunity database initialized successfully.")
    print("Student profile database initialized successfully.")


if __name__ == "__main__":
    initialize_database()
