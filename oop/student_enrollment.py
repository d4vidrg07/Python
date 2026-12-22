from course_data import Subjects

class Enrollment:

    _total_closed = 0
    _subject_counter = {}

    def __init__(self, enrollment_id, student):
        self.__id = enrollment_id
        self.__student = student
        self.__closed = False
        self.__subjects = []

    @property
    def id(self):
        return self.__id

    @property
    def student(self):
        return self.__student

    @property
    def closed(self):
        return self.__closed

    @property
    def total_credits(self):
        return sum(credit for _, credit, _ in self.__subjects)

    @property
    def total_amount(self):
        return sum(credit * price for _, credit, price in self.__subjects)

    def enroll(self, subject_code):
        if self.__closed:
            raise ValueError
        data = Subjects.info(subject_code)
        if data is None:
            raise ValueError
        if subject_code in [code for code, _, _ in self.__subjects]:
            raise ValueError
        _, credits, price = data
        if self.total_credits + credits > 30:
            raise ValueError
        self.__subjects.append((subject_code, credits, price))

    def close(self):
        if self.__closed:
            raise ValueError
        if not self.__subjects:
            raise ValueError
        self.__closed = True
        Enrollment._total_closed += 1
        for code, _, _ in self.__subjects:
            Enrollment._subject_counter[code] = (
                Enrollment._subject_counter.get(code, 0) + 1
            )

    def enrolled_subjects(self):
        return [code for code, _, _ in self.__subjects]

    def __str__(self):
        status = "Closed" if self.__closed else "Open"
        return (f"Enrollment {self.__id} of {self.__student}: "
                f"{len(self.__subjects)} subjects - {status} - "
                f"{self.total_credits} credits - Amount {self.total_amount:.2f}€")

    @classmethod
    def total_enrollments(cls):
        return cls._total_closed

    @classmethod
    def enrollments_in(cls, subject_code):
        return cls._subject_counter.get(subject_code, 0)
