from enum import Enum

class VehicleStatus(Enum):
    AVAILABLE = "Available"
    RESERVED = "Reserved"
    RENTED = "Rented"
    MAINTENANCE = "Maintenance"
    RETIRED = "Retired"

class ReservationStatus(Enum):
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    CANCELLED = "Cancelled"
    EXPIRED = "Expired"

class RentalStatus(Enum):
    OPEN = "Open"
    CLOSED = "Closed"
from enum import Enum

class VehicleStatus(Enum):
    AVAILABLE = "Available"
    RESERVED = "Reserved"
    RENTED = "Rented"
    MAINTENANCE = "Maintenance"
    RETIRED = "Retired"

class ReservationStatus(Enum):
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    CANCELLED = "Cancelled"
    EXPIRED = "Expired"

class RentalStatus(Enum):
    OPEN = "Open"
    CLOSED = "Closed"