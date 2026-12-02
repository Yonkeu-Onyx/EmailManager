"""The basic data shapes used everywhere in the project."""
from dataclasses import dataclass
from enum import Enum


class Category(str, Enum):
    IMPORTANT = "Important"
    PERSONAL = "Personal"
    UPDATES = "Updates"
    MARKETING = "Marketing"
    OTHER = "Other"


@dataclass(frozen=True)
class Email:
    sender: str
    subject: str
    body: str


@dataclass(frozen=True)
class Summary:
    category: Category
    text: str
