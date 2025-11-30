from datetime import date
from .enum import ReservationStatus, VehicleStatus
from .customer import Customer
from .vehicle import Vehicle


class Reservation:
    def __init__(
        self,
        reservation_id: str,
        customer: Customer,
        vehicle: Vehicle,
        branch_id: str,
        start_date: date,
        end_date: date,
        status: ReservationStatus = ReservationStatus.PENDING,
    ):
        self.reservation_id = reservation_id
        self.customer = customer
        self.vehicle = vehicle
        self.branch_id = branch_id
        self.start_date = start_date
        self.end_date = end_date
        self.status = status

    @property
    def reservation_id(self):
        return self.__reservation_id

    @reservation_id.setter
    def reservation_id(self, value):
        if not value or not value.strip():
            raise ValueError("reservation id must not be empty")
        self.__reservation_id = value.strip()

    @property
    def customer(self):
        return self.__customer

    @customer.setter
    def customer(self, value):
        if not isinstance(value, Customer):
            raise TypeError("customer must be a Customer instance")
        self.__customer = value

    @property
    def vehicle(self):
        return self.__vehicle

    @vehicle.setter
    def vehicle(self, value):
        if not isinstance(value, Vehicle):
            raise TypeError("vehicle must be a Vehicle instance")
        self.__vehicle = value

    @property
    def branch_id(self):
        return self.__branch_id

    @branch_id.setter
    def branch_id(self, value):
        if not value or not value.strip():
            raise ValueError("branch id must not be empty")
        self.__branch_id = value.strip().upper()

    @property
    def start_date(self):
        return self.__start_date

    @start_date.setter
    def start_date(self, value):
        if not isinstance(value, date):
            raise TypeError("start date must be a date object")
        self.__start_date = value

    @property
    def end_date(self):
        return self.__end_date

    @end_date.setter
    def end_date(self, value):
        if not isinstance(value, date):
            raise TypeError("end date must be a date object")
        if hasattr(self, "_Reservation__start_date") and value <= self.__start_date:
            raise ValueError("end date must be after start date")
        self.__end_date = value

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value):
        if not isinstance(value, ReservationStatus):
            raise TypeError("status must be a ReservationStatus value")
        self.__status = value

    def confirm(self):
        if self.status != ReservationStatus.PENDING:
            raise ValueError("Only pending reservations can be confirmed")
        if self.vehicle.status != VehicleStatus.AVAILABLE:
            raise ValueError("Vehicle is not available")
        if not self.customer.is_license_valid(self.end_date):
            raise ValueError("Customer's license is not valid for the rental period")
        self.status = ReservationStatus.CONFIRMED
        self.vehicle.mark_reserved()

    def cancel(self):
        if self.status not in (ReservationStatus.PENDING, ReservationStatus.CONFIRMED):
            raise ValueError("Only pending or confirmed reservations can be cancelled")
        prev = self.status
        self.status = ReservationStatus.CANCELLED
        if prev == ReservationStatus.CONFIRMED:
            self.vehicle.mark_available()

    def is_active_on(self, day: date) -> bool:
        return self.start_date <= day < self.end_date

    @property
    def expires_on(self):
        return self.start_date
