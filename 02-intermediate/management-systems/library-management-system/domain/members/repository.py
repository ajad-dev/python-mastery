from model import Member

from abc import ABC, abstractmethod


class MemberRepository(ABC):

    @abstractmethod
    def create(self, member : Member) -> None:
        pass

    @abstractmethod
    def read_by_id(self, member_id : str) -> Member | None:
        pass

    @abstractmethod
    def read_by_name(self, member_name : str) -> list[Member] | None:
        pass

    @abstractmethod
    def read_by_email(self, member_email : str) -> Member | None:
        pass

    @abstractmethod
    def update(self, member : Member) -> None:
        pass

    @abstractmethod
    def delete(self, member_id : str) -> None:
        pass