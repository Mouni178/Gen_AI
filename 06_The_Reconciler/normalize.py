
import re

def normalize(name):

    if not isinstance(name, str):
        return ""

    # Step 1: Convert to lowercase
    name = name.casefold()

    # Step 2: Standardize ampersand
    name = name.replace("&", " and ")

    # Step 3: Remove dots from abbreviations
    name = name.replace(".", "")

    # Step 4: Replace remaining punctuation with spaces
    name = re.sub(r"[^\w\s]", " ", name)

    # Step 5: Remove extra spaces
    name = re.sub(r"\s+", " ", name).strip()

    # Step 6: Standardize legal suffixes
    suffix_mapping = {

    # Private companies
    "private limited": "pvt ltd",
    "pvt limited": "pvt ltd",
    "pvt ltd": "pvt ltd",

    # Singapore and other company forms
    "pte limited": "pte ltd",
    "pte ltd": "pte ltd",
    "pty limited": "pty ltd",
    "pty ltd": "pty ltd",

    # Public companies
    "public limited company": "plc",
    "plc": "plc",

    # Limited companies
    "co limited": "co ltd",
    "co ltd": "co ltd",
    "limited": "ltd",
    "ltd": "ltd",

    # Incorporated companies
    "incorporated": "inc",
    "inc": "inc",

    # Corporations
    "corporation": "corp",
    "corp": "corp",

    # International legal forms
    "gmbh": "gmbh",
    "sarl": "sarl",
    "llc": "llc",
    "sa": "sa",
    "ag": "ag",
    "bv": "bv",
    "nv": "nv",
    "srl": "srl",
    "ab": "ab"
  }

    # Match longer suffixes first
    for suffix in sorted(suffix_mapping, key=len, reverse=True):

        if name == suffix or name.endswith(" " + suffix):

            prefix = name[:-len(suffix)].strip()

            if prefix:
                name = prefix + " " + suffix_mapping[suffix]
                break

    return name
