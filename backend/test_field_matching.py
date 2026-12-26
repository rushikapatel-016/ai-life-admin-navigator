
from field_matching import matches_field


def test_exact_match():
    result = matches_field(
        "Computer Engineering",
        "Computer Engineering",
    )

    assert result is True


def test_case_insensitive_match():
    result = matches_field(
        "COMPUTER ENGINEERING",
        "computer engineering",
    )

    assert result is True


def test_technology_category_match():
    result = matches_field(
        "Computer Engineering",
        "Technology",
    )

    assert result is True


def test_engineering_category_match():
    result = matches_field(
        "Mechanical Engineering",
        "Engineering",
    )

    assert result is True


def test_unsupported_comparison():
    result = matches_field(
        "Computer Engineering",
        "Medicine",
    )

    assert result is None


def test_missing_profile_field():
    result = matches_field(
        None,
        "Technology",
    )

    assert result is None


def test_missing_requirement():
    result = matches_field(
        "Computer Engineering",
        None,
    )

    assert result is None


if __name__ == "__main__":
    test_exact_match()
    test_case_insensitive_match()
    test_technology_category_match()
    test_engineering_category_match()
    test_unsupported_comparison()
    test_missing_profile_field()
    test_missing_requirement()

    print("All 7 field matching tests passed successfully!")
