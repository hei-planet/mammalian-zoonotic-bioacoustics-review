"""Group zoonotic-reservoir records into categories for plotting."""


def standardize_transmission_status(recipients: str) -> str:
    """Standardize transmission status for consistent categorization."""
    if not recipients or recipients.strip() == "":
        return "Unknown/Unpublished"

    recipients_lower = recipients.lower()

    if "no transmission to humans observed" in recipients_lower:
        return "No Transmission Observed"
    elif "transmission to humans observed" in recipients_lower:
        return "Transmission Observed"
    elif "potential transmission to humans" in recipients_lower:
        return "Potential Transmission"
    elif "unknown transmission to humans" in recipients_lower:
        return "Unknown Transmission"
    elif "in captivity" in recipients_lower:
        return "Captivity Only"
    else:
        return "Unknown/Unpublished"


def standardize_virus_category(virus: str) -> str:
    """Group viruses into broader categories for visualization."""
    if not virus or virus.lower().strip() in ["unknown", "unpublished", ""]:
        return "Unknown/Unpublished"

    virus_lower = virus.lower()

    # Rabies and Lyssaviruses
    if any(term in virus_lower for term in ["rabies", "lyssavirus", "eblv", "bblv"]):
        return "Rabies/Lyssavirus"

    # Coronaviruses
    elif "coronavirus" in virus_lower or "mers" in virus_lower:
        return "Coronavirus"

    # Hepatitis viruses
    elif "hepatitis" in virus_lower:
        return "Hepatitis"

    # Paramyxoviruses
    elif "paramyxovirus" in virus_lower:
        return "Paramyxovirus"

    # Hantaviruses
    elif any(term in virus_lower for term in ["hanta", "dobv", "tula", "htnv"]):
        return "Hantavirus"

    # Filoviruses (Marburg, Ebola, etc.)
    elif any(
        term in virus_lower for term in ["maarburg", "marburg", "hendra", "lassa"]
    ):
        return "Filovirus/High Risk"

    # Primate viruses
    elif any(term in virus_lower for term in ["siv", "sfv", "simian"]):
        return "Primate Viruses"

    # Bacterial diseases
    elif any(
        term in virus_lower
        for term in [
            "bacterial",
            "tuberculosis",
            "mycobacterium",
            "leptospira",
            "bartonella",
            "leshmania",
        ]
    ):
        return "Bacterial Diseases"

    # Parasites
    elif "parasites" in virus_lower:
        return "Parasites"

    # Bornaviruses
    elif "bornavirus" in virus_lower:
        return "Bornavirus"

    # Circoviruses
    elif "circovirus" in virus_lower:
        return "Circovirus"

    # Reoviruses
    elif "reovirus" in virus_lower:
        return "Reovirus"

    # Multiple/different families
    elif "different families" in virus_lower:
        return "Multiple Families"

    # Other specific viruses
    elif "kobuvirus" in virus_lower:
        return "Other RNA Viruses"
    elif "picorna" in virus_lower:
        return "Other RNA Viruses"

    else:
        return "Other/Unclassified"
