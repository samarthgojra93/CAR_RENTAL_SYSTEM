from abc import ABC, abstractmethod
import re

class Person(ABC):
    def __init__(self, first_name: str, last_name: str, email: str, id: str, phone: str | None = None):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.__id = id.strip()  # read-only
        self.phone = phone if phone is not None else ""

    @property
    def first_name(self):
        return self.__first_name

    @first_name.setter
    def first_name(self, value):
        if not value or not value.strip():
            raise ValueError("first name must not be empty")
        self.__first_name = value.strip().title()

    @property
    def last_name(self):
        return self.__last_name

    @last_name.setter
    def last_name(self, value):
        if not value or not value.strip():
            raise ValueError("last name must not be empty")
        self.__last_name = value.strip().title()

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, value):
        if not value or '@' not in value:
            raise ValueError("email address must not be empty and must contain '@'")
        self.__email = value.strip().lower()

    @property
    def id(self):
        return self.__id  # read-only

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, value: str):
        if value is None:
            self.__phone = ""
            return
        v = value.strip()
        if not v:
            self.__phone = ""
            return
        # allow + and digits, basic sanity
        if not re.fullmatch(r"\+?\d{7,}", v):
            raise ValueError("phone must be digits (optionally starting with '+') and at least 7 long")
        self.__phone = v

    @abstractmethod
    def role(self):
        pass

    @property
    def full_name(self):
        return f"{self.__first_name} {self.__last_name}"

    def __str__(self):
        return f"{self.role()}({self.full_name}, {self.email})"