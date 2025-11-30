from datetime import date
from .person import Person


class Customer(Person):
    def __init__(
        self,
        first_name: str,
        last_name: str,
        email: str,
        id: str,
        driver_license_no: str,
        license_expiry_date: date,
        phone: str | None = None,
    ):
        super().__init__(first_name, last_name, email, id, phone)
        self.driver_license_no = driver_license_no
        self.license_expiry_date = license_expiry_date

    @property
    def driver_license_no(self):
        return self.__driver_license_no

    @driver_license_no.setter
    def driver_license_no(self, value):
        if not value or not value.strip():
            raise ValueError("driver license number must not be empty")
        self.__driver_license_no = value.strip().upper()

    @property
    def license_expiry_date(self):
        return self.__license_expiry_date

    @license_expiry_date.setter
    def license_expiry_date(self, value):
        if not isinstance(value, date):
            raise TypeError("license_expiry_date must be a date object")
        if value < date.today():
            raise ValueError("driver license is expired")
        self.__license_expiry_date = value

    def role(self):
        return "Customer"

    def is_license_valid(self, on_date: date) -> bool:
        return self.license_expiry_date >= on_date
