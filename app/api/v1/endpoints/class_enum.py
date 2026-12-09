from enum import Enum


class HeroSort(str, Enum):
    NAME = "name"


class SortOrder(str, Enum):
    ASC = "asc"
    DESC = "desc"


class SortByAttack(str, Enum):
    MELEE = "melee"
    RANGE = "range"
