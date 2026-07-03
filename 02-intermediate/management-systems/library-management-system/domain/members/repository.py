from .model import Member
from abc import ABC, abstractmethod


class MemberRepository(ABC):

    @abstractmethod
    def create(self, member : Member) -> bool:
        pass

    @abstractmethod
    def read_by_id(self, member_id : str) -> Member | None:
        pass

    @abstractmethod
    def read_by_name(self, member_name : str) -> list[Member]:
        pass

    @abstractmethod
    def read_by_email(self, member_email : str) -> Member | None:
        pass

    @abstractmethod
    def update(self, member : Member) -> bool:
        pass

    @abstractmethod
    def delete(self, member_id : str) -> bool:
        pass


class InMemoryMemberRepository(MemberRepository):

    def __init__(self):
        self.member_repository: dict[str, Member] = {}

    def create(self, member: Member) -> bool:

        if member.id in self.member_repository:
            return False

        self.member_repository[member.id] = member
        return True

    def read_by_id(self, member_id: str) -> Member | None:

        if member_id not in self.member_repository:
            return None

        return self.member_repository[member_id]

    def read_by_name(self, member_name: str) -> list[Member]:

        members = []

        for member in self.member_repository.values():
            if member.name == member_name:
                members.append(member)
        return members

    def read_by_email(self, member_email: str) -> Member | None:

        for member in self.member_repository.values():
            if member.email == member_email:
                return member
        return None

    def update(self, member: Member) -> bool:

        if member.id not in self.member_repository:
            return False

        self.member_repository[member.id] = member
        return True

    def delete(self, member_id: str) -> bool:

        if member_id not in self.member_repository:
            return False

        del self.member_repository[member_id]
        return True