from course_data import Products

class Order:
    # Class attribute to count closed orders
    __closed_orders = 0

    def __init__(self, order_id, customer):
        # Private attributes (encapsulation)
        self.__order_id = order_id
        self.__customer = customer
        self.__open = True
        self.__lines = [] # List of tuples (product id, quantity)

    @property
    def id(self):
        return self.__order_id

    @property
    def customer(self):
        return self.__customer

    @property
    def closed(self):
        # Returns True if it is NOT open
        return not self.__open

    @property
    def total(self):
        total_sum = 0.0
        for product_id, qty in self.__lines:
            # We get the product info using the class method Products.stock
            info = Products.stock(product_id)
            if info:
                # info[1] is the unit price
                total_sum += info[1] * qty
        return total_sum

    def add(self, product_id, quantity=1):
        # 1. Validate type and quantity
        if not isinstance(quantity, int) or quantity < 1:
            raise ValueError("The quantity must be an integer greater than or equal to 1")

        # 2. Check whether the order is closed
        if not self.__open:
            raise ValueError("Products cannot be added to a closed order")

        # 3. Check product availability
        if Products.stock(product_id) is None:
            raise ValueError(f"Product {product_id} is not available")

        # We store the line as a tuple
        self.__lines.append((product_id, quantity))

    def close(self):
        if not self.__open:
            raise ValueError("The order is already closed")
        if len(self.__lines) == 0:
            raise ValueError("An order without lines cannot be closed")

        self.__open = False
        # Access the class attribute to keep the count
        Order.__closed_orders += 1

    def order_lines(self):
        # Returns the list of lines (the internal list, not a copy)
        return self.__lines

    @classmethod
    def total_orders(cls):
        return cls.__closed_orders

    def __str__(self):
        status = "Open" if self.__open else "Closed"
        return (f"Order {self.__order_id} of {self.__customer}: "
                f"{len(self.__lines)} lines - {status} - Total {self.total:.2f}€")
