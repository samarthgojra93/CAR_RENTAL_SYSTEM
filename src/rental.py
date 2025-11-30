from datetime import datetime
from enum import RentalStatus ,VehicleStatus
from customer import Customer
from vehicle import Vehicle
from reservation import Reservation
from math import ceil

class Rental:
    def __init__(
        self,
        rental_id: str,
        customer: Customer,
        vehicle: Vehicle,
        branch_id: str,
        pickup_datetime: datetime,
        expected_return_datetime: datetime,
        status: RentalStatus = RentalStatus.OPEN,
        reservation: Reservation | None = None
    ):
        
        self.rental_id = rental_id
        self.customer = customer
        self.vehicle = vehicle
        self.branch_id = branch_id
        self.pickup_datetime = pickup_datetime
        self.expected_return_datetime = expected_return_datetime
        self.status = status
        self.reservation = reservation

        self.return_datetime = None
        self.pickup_odometer = None
        self.return_odometer = None
        self.fuel_level_pickup = None
        self.fuel_level_return = None

    @property
    def rental_id(self):
        return self.__rental_id

    @rental_id.setter
    def rental_id(self, value):
        if not value or not str(value).strip():
            raise ValueError("rental id must not be empty")
        self.__rental_id = str(value).strip()

    @property
    def customer(self):
        return self.__customer

    @customer.setter
    def customer(self, value):
        if not isinstance(value, Customer):
            raise TypeError("customer must be a Customer instance")
        from datetime import datetime
        from math import ceil

        from src.enum import RentalStatus, VehicleStatus
        from src.customer import Customer
        from src.vehicle import Vehicle
        from src.reservation import Reservation


        class Rental:
            def __init__(
                self,
                rental_id: str,
                customer: Customer,
                vehicle: Vehicle,
                branch_id: str,
                pickup_datetime: datetime,
                expected_return_datetime: datetime,
                status: RentalStatus = RentalStatus.OPEN,
                reservation: Reservation | None = None,
            ):
                self.rental_id = rental_id
                self.customer = customer
                self.vehicle = vehicle
                self.branch_id = branch_id
                self.pickup_datetime = pickup_datetime
                self.expected_return_datetime = expected_return_datetime
                self.status = status
                self.reservation = reservation

                self.return_datetime = None
                self.pickup_odometer = None
                self.return_odometer = None
                self.fuel_level_pickup = None
                self.fuel_level_return = None

            @property
            def rental_id(self):
                return self.__rental_id

            @rental_id.setter
            def rental_id(self, value):
                if not value or not str(value).strip():
                    raise ValueError("rental id must not be empty")
                self.__rental_id = str(value).strip()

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
                if not value or not str(value).strip():
                    raise ValueError("branch id must not be empty")
                self.__branch_id = str(value).strip().upper()

            @property
            def reservation(self):
                return self.__reservation

            @reservation.setter
            def reservation(self, value):
                if value is not None and not isinstance(value, Reservation):
                    raise TypeError("reservation must be a Reservation or None")
                self.__reservation = value

            @property
            def pickup_datetime(self):
                return self.__pickup_datetime

            @pickup_datetime.setter
            def pickup_datetime(self, value):
                if not isinstance(value, datetime):
                    raise TypeError("pickup_datetime must be a datetime object")
                self.__pickup_datetime = value

            @property
            def expected_return_datetime(self):
                return self.__expected_return_datetime

            @expected_return_datetime.setter
            def expected_return_datetime(self, value):
                if not isinstance(value, datetime):
                    raise TypeError("expected_return_datetime must be a datetime object")
                if hasattr(self, "_Rental__pickup_datetime") and value <= self.__pickup_datetime:
                    raise ValueError("expected return must be after pickup")
                self.__expected_return_datetime = value

            @property
            def status(self):
                return self.__status

            @status.setter
            def status(self, value):
                if not isinstance(value, RentalStatus):
                    raise TypeError("status must be a RentalStatus value")
                self.__status = value

            @property
            def return_datetime(self):
                return self.__return_datetime

            @return_datetime.setter
            def return_datetime(self, value):
                if value is not None and not isinstance(value, datetime):
                    raise TypeError("return_datetime must be a datetime or None")
                self.__return_datetime = value

            @property
            def pickup_odometer(self):
                return self.__pickup_odometer

            @pickup_odometer.setter
            def pickup_odometer(self, value):
                if value is not None:
                    if not isinstance(value, (int, float)):
                        raise TypeError("pickup_odometer must be a number or None")
                    if value < 0:
                        raise ValueError("pickup_odometer cannot be negative")
                    value = float(value)
                self.__pickup_odometer = value

            @property
            def return_odometer(self):
                return self.__return_odometer

            @return_odometer.setter
            def return_odometer(self, value):
                if value is not None:
                    if not isinstance(value, (int, float)):
                        raise TypeError("return_odometer must be a number or None")
                    if value < 0:
                        raise ValueError("return_odometer cannot be negative")
                    value = float(value)
                self.__return_odometer = value

            @property
            def fuel_level_pickup(self):
                return self.__fuel_level_pickup

            @fuel_level_pickup.setter
            def fuel_level_pickup(self, value):
                if value is not None:
                    if not isinstance(value, (int, float)):
                        raise TypeError("fuel_level_pickup must be a number between 0 and 1 or None")
                    if not (0.0 <= float(value) <= 1.0):
                        raise ValueError("fuel_level_pickup must be between 0.0 and 1.0")
                    value = float(value)
                self.__fuel_level_pickup = value

            @property
            def fuel_level_return(self):
                return self.__fuel_level_return

            @fuel_level_return.setter
            def fuel_level_return(self, value):
                if value is not None:
                    if not isinstance(value, (int, float)):
                        raise TypeError("fuel_level_return must be a number between 0 and 1 or None")
                    if not (0.0 <= float(value) <= 1.0):
                        raise ValueError("fuel_level_return must be between 0.0 and 1.0")
                    value = float(value)
                self.__fuel_level_return = value

            def pickup(self, pickup_odometer: float, fuel_level_pickup: float) -> None:
                if self.status != RentalStatus.OPEN:
                    raise ValueError("rental must be open to pickup")
                if self.vehicle.status not in (VehicleStatus.AVAILABLE, VehicleStatus.RESERVED):
                    raise ValueError("vehicle is not available for pickup")
                if not isinstance(pickup_odometer, (int, float)) or pickup_odometer < 0:
                    raise ValueError("pickup_odometer must be a non-negative number")
                if not isinstance(fuel_level_pickup, (int, float)):
                    raise TypeError("fuel_level_pickup must be a number between 0.0 and 1.0")
                if not (0.0 <= float(fuel_level_pickup) <= 1.0):
                    raise ValueError("fuel_level_pickup must be between 0.0 and 1.0")
                self.pickup_odometer = float(pickup_odometer)
                self.fuel_level_pickup = float(fuel_level_pickup)
                self.vehicle.mark_rented()

            def close_return(
                self,
                return_datetime: datetime,
                return_odometer: float,
                fuel_level_return: float,
                per_km: float = 0.0,
                late_fee_per_hour: float = 0.0,
                fuel_fee_per_unit: float = 0.0,
            ) -> dict:
                if self.status != RentalStatus.OPEN:
                    raise ValueError("rental must be OPEN to close")
                if not isinstance(return_datetime, datetime):
                    raise TypeError("return date time must be a datetime")
                if return_datetime < self.pickup_datetime:
                    raise ValueError("return date time cannot be before pickup date time")
                if self.pickup_odometer is None or self.fuel_level_pickup is None:
                    raise ValueError("pickup must be completed before closing the rental")
                if not isinstance(return_odometer, (int, float)):
                    raise TypeError("return_odometer must be a number")
                if float(return_odometer) < float(self.pickup_odometer):
                    raise ValueError("return_odometer cannot be less than pickup_odometer")
                if not isinstance(fuel_level_return, (int, float)):
                    raise TypeError("fuel level return must be a number")
                fuel_level_return = float(fuel_level_return)
                if not (0.0 <= fuel_level_return <= 1.0):
                    raise ValueError("fuel level return must be between 0.0 and 1.0")
                self.return_datetime = return_datetime
                self.return_odometer = return_odometer
                self.fuel_level_return = fuel_level_return

                seconds = (self.return_datetime - self.pickup_datetime).total_seconds()
                days = max(1, ceil(seconds / 86400))

                base = days * float(self.vehicle.daily_rate)

                km = max(0.0, float(self.return_odometer) - float(self.pickup_odometer))
                mileage_fee = km * float(per_km)

                if self.return_datetime > self.expected_return_datetime:
                    late_seconds = (self.return_datetime - self.expected_return_datetime).total_seconds()
                    hours_late = ceil(late_seconds / 3600)
                    late_fee = hours_late * float(late_fee_per_hour)
                else:
                    late_fee = 0.0

                if self.fuel_level_return < self.fuel_level_pickup:
                    missing = float(self.fuel_level_pickup) - float(self.fuel_level_return)
                    fuel_fee = missing * float(fuel_fee_per_unit)
                else:
                    fuel_fee = 0.0

                base = round(base, 2)
                mileage_fee = round(mileage_fee, 2)
                late_fee = round(late_fee, 2)
                fuel_fee = round(fuel_fee, 2)
                total = round(base + mileage_fee + late_fee + fuel_fee, 2)

                self.status = RentalStatus.CLOSED
                self.vehicle.mark_available()

                return {
                    "days": days,
                    "base": base,
                    "mileage_fee": mileage_fee,
                    "late_fee": late_fee,
                    "fuel_fee": fuel_fee,
                    "total": total,
                }
