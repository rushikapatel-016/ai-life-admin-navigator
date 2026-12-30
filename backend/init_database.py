
from opportunity_repository import initialize_opportunity_table
from student_repository import initialize_student_table
from application_repository import initialize_application_table
from seed_demo_data import seed_demo_opportunities, seed_demo_profile


def initialize_database():
    initialize_opportunity_table()
    initialize_student_table()
    initialize_application_table()

    seed_demo_opportunities()
    seed_demo_profile()

    print("Opportunity database initialized successfully.")
    print("Student profile database initialized successfully.")
    print("Application tracking database initialized successfully.")


if __name__ == "__main__":
    initialize_database()
