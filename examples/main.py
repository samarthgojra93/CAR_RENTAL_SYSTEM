from datetime import date, datetime, timedelta
import os
import sys

# Ensure project root is on sys.path so `src` package is importable when running examples directly
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.enum import VehicleStatus
from src.customer import Customer
from src.car import Car
from src.reservation import Reservation
from src.rental import Rental


def main():
    customer = Customer(
        first_name="Samarth",
        last_name="Gojra",
        email="samarth@example.com",
        id="CUST-1001",
        driver_license_no="IL-9876543",
        license_expiry_date=date(2028, 6, 30),
        phone="+972501234567",
    )

    car = Car(
        vin="VIN-001-ABC",
        plate_no="12-345-67",
        make="Toyota",
        model="Corolla",
        year=2022,
        odometer_km=15000,
        status=VehicleStatus.AVAILABLE,
        daily_rate=120.0,
        branch_id="JLM",
        seats=5,
        transmission="auto",
        fuel_type="hybrid",
    )

    print("Customer:", customer.full_name)
    print("Vehicle:", car.vehicle_type(), car.make, car.model, car.year)
    print("Vehicle status:", car.status.value)
    print("-" * 50)

    start = date.today()
    end = start + timedelta(days=2)
    res = Reservation(
        reservation_id="RES-2001",
        customer=customer,
        vehicle=car,
        branch_id="JLM",
        start_date=start,
        end_date=end,
    )

    res.confirm()
    print("Reservation confirmed:", res.reservation_id)
    print("Vehicle status after confirm:", car.status.value)
    print("-" * 50)

    pickup_dt = datetime.now()
    expected_return_dt = pickup_dt + timedelta(days=2)

    rental = Rental(
        rental_id="RNT-3001",
        customer=customer,
        vehicle=car,
        branch_id="JLM",
        pickup_datetime=pickup_dt,
        expected_return_datetime=expected_return_dt,
        reservation=res,
    )

    rental.pickup(pickup_odometer=15000, fuel_level_pickup=0.8)
    print("Picked up vehicle. Status:", car.status.value)
    print("-" * 50)

    return_dt = pickup_dt + timedelta(days=2, hours=2)
    receipt = rental.close_return(
        return_datetime=return_dt,
        return_odometer=15150,
        fuel_level_return=0.6,
        per_km=0.5,              
        late_fee_per_hour=20.0,  
        fuel_fee_per_unit=200.0,  
    )

    print("Vehicle returned. Status:", car.status.value)
    print("Rental status:", rental.status.name)
    print("---- Receipt ----")
    for k, v in receipt.items():
        print(f"{k:12}: {v}")


if __name__ == "__main__":
    main()