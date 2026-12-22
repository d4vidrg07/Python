"""Singly linked list written from scratch: insert, remove, show and iterate.

Some methods are unfinished or have known bugs; see the README and the
expected failures in test_linked_lists.py.
"""


class Client:
    def __init__(self, name, total_cost):
        self.name = name
        self.total_cost = total_cost

    def __str__(self):
        return f"{self.name}: {self.total_cost}"


class MyList():
    class Node:
        def __init__(self, value, next=None):
            self.value = value
            self.next = next

    def __init__(self):
        self.first = None
        self.last = None
        self._size = 0


    # --- ADD ---
    def add_first(self, value):
        new_node = self.Node(value)
        if self.first is None:
            self.first = new_node
            self.last = new_node
        else:
            # the new node points to the old first node
            new_node.next = self.first
            self.first = new_node

        self._size += 1

    def add_last(self, value):
        new_node = self.Node(value)
        # empty list
        if self.first is None:
            self.first = new_node
            self.last = new_node
        else:
            self.last.next = new_node
            self.last = new_node
        self._size += 1

    def add_sorted(self, value):
        # new node
        new_node = self.Node(value)
        # empty list
        if self.first is None:
            self.add_first(value)
            return
        # it is the smallest value
        elif self.first.value > value:
            self.add_first(value)
            return
        else:
            pointer = self.first
            while pointer.next is not None and pointer.next.value < value:
                pointer = pointer.next
            # it is the largest value
            if pointer.next is None:
                self.add_last(value)
            # otherwise
            else:
                # link the new node between the pointer and its next node
                new_node.next = pointer.next
                pointer.next = new_node
                self._size += 1


    def add_at(self, value, index):
        # new node
        new_node = self.Node(value)
        # invalid index
        if index < 0 or index > self._size:
            print("Invalid index")
            return
        elif index == 0:
                self.add_first(value)
        elif index == self._size:
                self.add_last(value)
        # otherwise
        else:
            pointer = self.first
            i = 0
            while pointer is not None and i < index-1:
                pointer = pointer.next
                i += 1

            new_node.next = pointer.next
            pointer.next = new_node
            self._size += 1


    # number of elements; every add and remove method has to keep it up to date
    @property
    def size(self):
        return self._size

    # --- SHOW AND CALCULATE ---
    def show(self):
        if self.first is None:
            print("Empty List: [None]")
            return

        elements = []
        pointer = self.first
        while pointer is not None:
            # Client objects use their own __str__
            val = str(pointer.value)
            elements.append(f"[{val}]")
            pointer = pointer.next

        # join with arrows and add the final None, like a diagram of the list
        diagram = " -> ".join(elements) + " -> None"
        print(diagram)


    # add up all the values
    def sum_values(self):
        total = 0
        pointer = self.first
        while pointer is not None:
            total += pointer.value

        return total

    # --- REMOVE ---
    def remove_first(self):
        if self.first is None:
            return None

        removed_value = self.first.value

        self.first = self.first.next
        self._size -= 1

        if self.first is None:
            self.last = None

        return removed_value

    def remove_last(self):
        if self.first is None:
            return None
        elif self.first == self.last:
            removed_value = self.first.value
            self.first = self.last = None
            return removed_value
        else:
            pointer = self.first
            while pointer.next.next is not None:
                pointer = pointer.next

            pointer.next = None
            self.last = pointer
            self._size -= 1

    def remove_at(self, index):
        if index < 0 or index > self.size:
            print("OUT OF RANGE")
            return
        elif index == 0:
            return None
        else:
            pointer = self.first
            i = 0
            while i < index-1:
                pointer = pointer.next
                i += 1

            pointer.next = pointer.next.next
            if pointer.next is None:
                self.last = pointer

            self._size -= 1


    def remove_value(self, value):
        # remove the node if its value matches
        if self.first is None:
            return None
        while self.first.value == value and self.first is not None:
            self.remove_first()
        else:
            pointer = self.first
            while pointer.next is not None and pointer.next.value != value:
                pointer = pointer.next
            if pointer.next is None:
                print("value not found")
                pass
            else:
                pointer.next = pointer.next.next
                if pointer.next is None:
                    self.last = pointer
                self._size -= 1


    def remove_by_type(self, type_to_remove):
        # example: remove every str
        if self.first is None:
            return None
        # matches at the start of the list
        while type(self.first.value) == type_to_remove and self.first is not None:
            self.remove_first()
        # otherwise
        else:
            pointer = self.first
            while pointer.next is not None and type(pointer.next.value) != type_to_remove:
                pointer = pointer.next
                # the type is not in the list
                if pointer.next is None:
                    print("type not found")
                    pass
                else:
                    pointer.next = pointer.next.next
                    if pointer.next is None:
                        self.last = pointer
                    self._size -= 1


    # --- NOT FINISHED YET ---
    def split(self):
        """
        Goal: keep the even values in this list and return a new
        list with the odd ones. Not implemented yet.
        """
        new_list = MyList()
        return new_list

    def union(self, other_list):
        """
        Goal: union of this list and the given one, without
        duplicates. Not implemented yet.
        """
        pass

    def true_size(self):
        """Goal: count the nodes with a loop. Not implemented yet."""

    def iter(self):
        pointer = self.first
        while pointer:
            yield pointer.value
            pointer = pointer.next


if __name__ == "__main__":
    my_list = MyList()
    my_list.add_first(10)
    my_list.add_last(20)
    my_list.add_last(30)
    my_list.add_first(5)
    my_list.add_at(15, 2)
    my_list.show()                          # 5 -> 10 -> 15 -> 20 -> 30
    print("Size:", my_list.size)

    print("Removed:", my_list.remove_first())
    my_list.remove_at(1)
    my_list.show()                          # 10 -> 20 -> 30

    sorted_list = MyList()
    for number in [50, 10, 30]:
        sorted_list.add_sorted(number)
    sorted_list.show()                      # 10 -> 30 -> 50

    clients = MyList()
    clients.add_last(Client("Ana", 50))
    clients.add_last(Client("Pepe", 30))
    clients.show()
