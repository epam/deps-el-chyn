from dataclasses import dataclass

from .value_data import ValueData

__all__ = ["NerData"]


@dataclass
class NerData:
    key: str
    values: list[ValueData]

    @classmethod
    def from_dict(cls, ner_data: dict) -> "NerData":
        return cls(
            key=ner_data["key"],
            values=[
                ValueData.from_dict(value_data) for value_data in ner_data["values"]
            ],
        )
