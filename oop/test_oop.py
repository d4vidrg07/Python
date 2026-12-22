import pytest

from bank_account import BankAccount
from order_class import Order
from playlist import Playlist
from student_enrollment import Enrollment
from transport_card import TransportCard


@pytest.mark.xfail(
    strict=True, raises=AttributeError,
    reason="known bug: the counter is declared as __total_accounts but used as _total_accounts")
def test_bank_account():
    account = BankAccount("Ana")
    account.deposit(100)
    account.withdraw(30)
    assert account.balance == 70
    assert BankAccount.get_total_accounts() == 1


def test_order_total_and_closing():
    closed_before = Order.total_orders()
    order = Order(1, "Ana")
    order.add("P1", 2)
    order.add("P2")
    assert order.total == pytest.approx(49.5)
    order.close()
    assert order.closed
    assert Order.total_orders() == closed_before + 1
    assert str(order) == "Order 1 of Ana: 2 lines - Closed - Total 49.50€"


@pytest.mark.parametrize("product, quantity", [("P1", 0), ("P1", 1.5), ("unknown", 1)])
def test_order_rejects_invalid_lines(product, quantity):
    with pytest.raises(ValueError):
        Order(1, "Ana").add(product, quantity)


def test_order_cannot_change_after_closing():
    order = Order(1, "Ana")
    with pytest.raises(ValueError):
        order.close()                   # no lines yet
    order.add("P1")
    order.close()
    with pytest.raises(ValueError):
        order.add("P2")


def test_playlist():
    playlist = Playlist("Focus", "playlist-test")
    playlist.add("S1")
    playlist.add("S2")
    assert playlist.total_songs == 2
    assert playlist.total_duration == 420
    playlist.make_private()
    assert not playlist.public
    assert Playlist.private_of("playlist-test") == 1
    with pytest.raises(ValueError):
        playlist.add("S1")


def test_enrollment_limits():
    enrollment = Enrollment(1, "Ana")
    for code in ["CS1", "CS2", "CS3"]:
        enrollment.enroll(code)
    assert enrollment.total_credits == 30
    assert enrollment.total_amount == pytest.approx(360)
    with pytest.raises(ValueError):
        enrollment.enroll("CS4")        # more than 30 credits
    enrollment.close()
    assert enrollment.closed
    assert Enrollment.enrollments_in("CS1") == 1


def test_enrollment_rejects_duplicates_and_unknown_subjects():
    enrollment = Enrollment(2, "Luis")
    enrollment.enroll("CS3")
    for code in ["CS3", "unknown"]:
        with pytest.raises(ValueError):
            enrollment.enroll(code)


def test_transport_card():
    card = TransportCard("card-test")
    card.top_up(10)
    card.travel(4)
    card.travel(4)
    assert card.balance == 2
    with pytest.raises(ValueError):
        card.travel(4)                  # not enough balance
    assert TransportCard.trips_of("card-test") == 2


def test_transport_card_numbers_are_consecutive():
    first, second = TransportCard("a"), TransportCard("b")
    assert int(second.card_number[3:]) == int(first.card_number[3:]) + 1
