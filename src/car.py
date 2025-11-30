from src.vehicle import Vehicle


class Car(Vehicle):
    def __init__(
        self,
        vin,
        plate_no,
        make,
        model,
        year,
        odometer_km,
        status,
        daily_rate,
        branch_id,
        seats,
        transmission,
        fuel_type,
    ):
        super().__init__(vin, plate_no, make, model, year, odometer_km, status, daily_rate, branch_id)
        self.seats = seats
        self.transmission = transmission
        self.fuel_type = fuel_type

    @property
    def seats(self):
        return self.__seats

    @seats.setter
    def seats(self, value: int):
        if not isinstance(value, int):
            raise ValueError("seats must be an integer")
        if value <= 0:
            raise ValueError("seats must be greater than 0")
        self.__seats = int(value)

    @property
    def transmission(self):
        return self.__transmission

    @transmission.setter
    def transmission(self, value: str):
        if not isinstance(value, str):
            raise ValueError("transmission must be string")
        value = value.strip().lower()
        if value not in ("auto", "manual"):
            raise ValueError("transmission must be 'auto' or 'manual'")
        self.__transmission = value

    @property
    def fuel_type(self):
        return self.__fuel_type

    @fuel_type.setter
    def fuel_type(self, value: str):
        if not isinstance(value, str):
            raise ValueError("fuel_type must be a string")
        value = value.strip().lower()
        if value not in ("petrol", "diesel", "hybrid", "ev"):
            raise ValueError("invalid fuel type")
        self.__fuel_type = value

    def vehicle_type(self):
        return "Car"
    

