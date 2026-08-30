def validate_email(email : str) -> dict[str,str]:

    if email.count("@") != 1:
        return {"message" : "email should have exactly consist one '@'."}
    
    if email.count(" "):
        return {"message" : "email should not consist spaces."}

    email_parts = email.split("@")

    if not email_parts[0]:
        return {"message" : "email should consist characters before the '@'."}
    
    if not email_parts[1]:
        return {"message" : "email should consist characters after the '@'."}
    
    if "." not in email_parts[1]:
        return {"message" : "email should consist at least one '.' in the domain part."}
    
    return {"message" : "email has no any errors."}