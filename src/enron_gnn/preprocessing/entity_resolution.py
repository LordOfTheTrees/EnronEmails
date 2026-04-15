"""Map multiple addresses to person-level node IDs; document ambiguous merges explicitly."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class EntityResolver:
    """Placeholder registry for address → person_id rules."""

    address_to_person: dict[str, str] = field(default_factory=dict)
    ambiguous_notes: list[str] = field(default_factory=list)

    def resolve(self, address: str) -> str:
        return self.address_to_person.get(address, address)
