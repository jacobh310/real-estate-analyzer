from dataclasses import dataclass, field


@dataclass
class SearchFilters:
    location: str
    property_type: list[str] = field(default_factory=lambda: ["single_family"])
    min_price: int | None = None
    max_price: int | None = None
    min_beds: int | None = None
    max_beds: int | None = None
    min_baths: float | None = None
    max_baths: float | None = None
