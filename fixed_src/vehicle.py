from .enum import VehicleStatus


class Vehicle:
    def __init__(
        self,
        vin: str,
        plate_no: str,
        make: str,
        model: str,
        year: int,
        odometer_km: float,
        status: VehicleStatus,
        daily_rate: float,
        branch_id: str,
    ):
        self.vin = vin
        self.plate_no = plate_no
        self.make = make
        self.model = model
        self.year = int(year)
        self.odometer_km = float(odometer_km)
        if not isinstance(status, VehicleStatus):
            raise TypeError("status must be a VehicleStatus value")
        self.status = status
        self.daily_rate = float(daily_rate)
        self.branch_id = str(branch_id).strip().upper()

    def vehicle_type(self):
        return "Vehicle"

    def mark_reserved(self):
        self.status = VehicleStatus.RESERVED

    def mark_available(self):
        self.status = VehicleStatus.AVAILABLE

    def mark_rented(self):
        self.status = VehicleStatus.RENTED

    def __str__(self):
        return f"{self.vehicle_type()} {self.make} {self.model} ({self.plate_no})"
