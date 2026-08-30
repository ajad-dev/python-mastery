from .model import Member
from abc import ABC, abstractmethod
import json
import os
from dataclasses import asdict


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


class JsonMemberRepository(MemberRepository):

    def __init__(self, filepath: str = "data/members.json") -> None:
        self.filepath = filepath

        if not os.path.exists(self.filepath):
            with open(self.filepath, "w") as f:
                json.dump({}, f)             


    def _load_data(self) -> dict[str, Member]:

        with open(self.filepath, "r") as f:
            raw_dict = json.load(f)

        members = {}
        for member_id, member_data in raw_dict.items():
            members[member_id] = Member(**member_data)
        return members

    def _save_data(self, members : dict[str, Member]):

        with open(self.filepath, "w") as f:
            raw_dict = {member_id : asdict(member_data) for member_id, member_data in members.items()}
            json.dump(raw_dict, f, indent=4)

    def create(self, member : Member) -> bool:

        members = self._load_data()

        if member.id in members:
            return False

        members[member.id] = member
        self._save_data(members)
        return True        

    def read_by_id(self, member_id : str) -> Member | None:
        
        members = self._load_data()

        if member_id not in members:
            return None

        return members[member_id]

    def read_by_name(self, member_name : str) -> list[Member]:
        
        members = self._load_data()
        
        member_list = []
        for member_data in members.values():
            if member_data.name == member_name:
                member_list.append(member_data)
        return member_list
        

    def read_by_email(self, member_email : str) -> Member | None:
        
        members = self._load_data()

        for member_data in members.values():
            if member_data.email == member_email:
                return member_data
        return None


    def update(self, member : Member) -> bool:
        
        members = self._load_data()

        if member.id not in members:
            return False

        members[member.id] = member
        self._save_data(members)
        return True


    def delete(self, member_id : str) -> bool:
        
        members = self._load_data()

        if member_id not in members:
            return False

        del members[member_id]
        self._save_data(members)
        return True