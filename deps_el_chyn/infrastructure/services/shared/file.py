__all__ = ["File"]

from deps_el_chyn.domain.guards import Guard, ImmutableCheck


class File:
    name = Guard[str](str, ImmutableCheck())
    content = Guard[bytes](bytes, ImmutableCheck())

    def __init__(self, name: str, content: bytes) -> None:
        self.name = name
        self.content = content

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, self.__class__)
            and self.name == other.name
            and self.content == other.content
        )
