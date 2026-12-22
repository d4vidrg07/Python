class TransportCard:
    next_number = 1000001
    _all_cards = []

    def __init__(self, holder):
        self._holder = holder
        self._balance = 0.0
        self._trips_made = 0

        self._card_number = f'TC-{TransportCard.next_number}'
        TransportCard.next_number += 1
        TransportCard._all_cards.append(self)

    @property
    def card_number(self):
        return self._card_number

    @property
    def holder(self):
        return self._holder

    @property
    def balance(self):
        return self._balance

    @property
    def trips_made(self):
        return self._trips_made


    def top_up(self, amount):
        if amount <= 0:
            raise ValueError
        self._balance += amount

    def travel(self, trip_cost):
        if trip_cost < 0:
            raise ValueError
        if self._balance < trip_cost:
            raise ValueError
        self._balance -= trip_cost
        self._trips_made += 1


    @classmethod
    def total_cards_issued(cls):
        return len(cls._all_cards)    #it only needs the count
    @classmethod
    def trips_of(cls, holder_name):
        total_trips = 0
        for card in cls._all_cards:
            if card.holder == holder_name:
                total_trips += card.trips_made
        return total_trips

    def __str__(self):
        return f'{self._card_number} - Holder: {self._holder}, Balance: {self._balance}, Trips: {self._trips_made}'
