from templates import templates

def generate_email(email_type, name, details):
    """
    Generates an email based on the selected template.
    """

    template = templates[email_type]

    email = template.format(
        name=name,
        details=details
    )

    return email