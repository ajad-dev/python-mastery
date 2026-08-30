from .model import Member
from .repository import MemberRepository 
from core.exceptions import MemberAlreadyExistsError, MemberNotFoundError, InvalidMemberFineError

class MemberService:

    def __init__(self, member_repository : MemberRepository):
        self.member_repository = member_repository
    
    def create_member(self, 
                      member_id: str,
                      member_name: str,
                      member_email: str,
                      ) -> Member:
        
        member = Member(member_id, member_name, member_email)

        create = self.member_repository.create(member)

        if not create:
            raise MemberAlreadyExistsError(f"Member with ID {member_id} already exists.")
        
        return member
    
    def get_member_by_id(self, member_id: str) -> Member:

        member = self.member_repository.read_by_id(member_id)

        if not member:
            raise MemberNotFoundError(f"Member with ID {member_id} not found.")
        
        return member
    
    def get_members_by_name(self, member_name: str) -> list[Member]:

        members = self.member_repository.read_by_name(member_name)

        if not members:
            raise MemberNotFoundError(f"No members found with name {member_name}.")
        
        return members
    
    def get_member_by_email(self, member_email: str) -> Member:

        member = self.member_repository.read_by_email(member_email)

        if not member:
            raise MemberNotFoundError(f"Member with email {member_email} not found.")
        
        return member
    
    def update_member(self,
                      member_id: str,
                      member_name: str,
                      member_email: str,
                      ) -> Member:
        
        
        member = self.member_repository.read_by_id(member_id)

        if member is None:
            raise MemberNotFoundError(f"Member with ID {member_id} not found.")

        if member_name:
            member.name = member_name
        if member_email:
            member.email = member_email


        self.member_repository.update(member)

        
        return member
    
    def pay_fine(self, member_id: str, amount: float) -> Member:

        member = self.member_repository.read_by_id(member_id)

        if member is None:
            raise MemberNotFoundError(f"Member with ID {member_id} not found.")
        
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        
        if amount != member.unpaid_fines:
            raise InvalidMemberFineError(f"Amount {amount} does not match unpaid fines of {member.unpaid_fines} for member with ID {member_id}.")
    
        member.unpaid_fines = 0.0
        self.member_repository.update(member)

        return member
    
    def delete_member(self, member_id: str) -> Member:

        member = self.member_repository.read_by_id(member_id)

        if member is None:
            raise MemberNotFoundError(f"Member with ID {member_id} not found.")

        self.member_repository.delete(member_id)

        return member