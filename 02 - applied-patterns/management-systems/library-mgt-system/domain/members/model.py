from dataclasses import dataclass

@dataclass
class Member:
    id : str
    name : str
    email : str
    unpaid_fines : float = 0.0