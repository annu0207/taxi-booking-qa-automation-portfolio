
import pytest
from app.main import calculate_fare


def test_standard_trip():
    assert calculate_fare(10, 20) == 300


def test_long_trip():
    assert calculate_fare(20, 30) == 500


def test_decimal_distance():
    assert calculate_fare(2.5, 10) == 137.5



def test_zero_distance():
    assert calculate_fare(0, 0) == 50

    # Negative values for distance and time tests
    

def test_negative_distance():
    with pytest.raises(
        ValueError,
        match="Distance cannot be negative"
    ):
        calculate_fare(-2.5, 10)




def test_negative_time():
    with pytest.raises(
        ValueError,
        match="Travel time cannot be negative"
    ):
        calculate_fare(10, -5)

        # Bondary value Analysis test for zero distance and time

def test_zero_distance_and_time():
    actual = calculate_fare(0, 0)
    assert actual == 50

def test_negative_boundary_distance():
    with pytest.raises(ValueError):
        calculate_fare(-0.01, 0)

def test_small_positive_boundary_distance():
    actual = calculate_fare(0.01, 0)
    assert actual == pytest.approx(50.15)    

    #Equivalance partitioning tests for distance 

@pytest.mark.parametrize(
    "distance, expected",
    [
        (-5, "invalid"),
        (0, 50),
        (2.5, 87.5),
        (10, 200),
    ],
    ids=[
        "invalid_distance",
        "zero_distance",
        "decimal_distance",
        "normal_distance",
    ],
)
def test_distance_partitions(distance, expected):

    if expected == "invalid":
        with pytest.raises(ValueError):
            calculate_fare(distance, 0)
    else:
        actual = calculate_fare(distance, 0)
        assert actual == pytest.approx(expected)


@pytest.mark.parametrize(
    "distance, expected",
    [
        (0, 50),
        (2.5, 87.5),
        (10, 200),
    ],
    ids=["zero_distance", "decimal_distance", "normal_distance"],
)
def test_valid_distance_partition(distance, expected):
    actual = calculate_fare(distance, 0)
    assert actual == pytest.approx(expected)


@pytest.mark.parametrize(
    "distance",
    [-5, -1, -0.01],
    ids=["negative_5", "negative_1", "negative_0_01"],
)
def test_invalid_distance_partition(distance):
    with pytest.raises(ValueError, match="Distance cannot be negative"):
        calculate_fare(distance, 0)

@pytest.mark.parametrize(
    "distance",
    [-5, 0, -0.01,2.5,100],
    ids=["negative_5", "zero", "negative_0_01", "decimal", "large"],
)
def test_distance_equivalence_partitions(distance):
    if distance < 0:
        with pytest.raises(ValueError, match="Distance cannot be negative"):
            calculate_fare(distance, 0)        
    else:
        actual = calculate_fare(distance, 0)
        assert actual == pytest.approx(50 + distance * 15)   
      