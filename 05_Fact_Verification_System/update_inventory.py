import pandas as pd

# Step 1: Load the research inventory
file_path = "research/claim_inventory.csv"

df = pd.read_csv(
    file_path,
    dtype=str,
    keep_default_na=False
)

# Step 2: Create reasoning column if it doesn't exist
if "reasoning" not in df.columns:
    df["reasoning"] = ""


# Step 3: Store verified claim details
updates = {

    "c-01": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/Pages/ViewDetails.aspx?chapter=21&clang=_en&mtdsg_no=XXI-10&src=TREATY",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "The UN Treaty Collection confirms that the BBNJ Agreement entered into force on 17 January 2026."
    },

    "c-02": {
        "verification_status": "Completed",
        "primary_source": "https://www.wto.org/english/thewto_e/whatis_e/tif_e/org6_e.htm",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "The WTO had 166 members as of the reference date, not 164."
    },

    "c-03": {
        "verification_status": "Completed",
        "primary_source": "https://2021-2025.state.gov/wp-content/uploads/2024/03/NATO-North-Atlantic-Treaty-Notification-of-Deposit-of-Instrument-Sweden-March-7-2024.pdf",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "The official deposit notification confirms Sweden deposited its accession instrument on 7 March 2024."
    },

    "c-04": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/doc/Publication/CN/2025/CN.225.2025-Eng.pdf",
        "verdict": "unverifiable",
        "confidence": "0.85",
        "reasoning": "The public withdrawal notification does not establish whether Hungary commissioned the alleged internal legal assessment or what it concluded."
    },

    "c-05": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/pages/viewdetails.aspx?chapter=18&mtdsg_no=xviii-10&src=ind",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "The UN Treaty Collection distinguishes 137 signatories from 125 States Parties."
    },

    "c-06": {
        "verification_status": "Completed",
        "primary_source": "https://www.nato.int/en/about-us/organization/founding-treaty",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "NATO's founding treaty records its signature on 4 April 1949 by twelve countries."
    },

    "c-07": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/pages/ViewDetails.aspx?chapter=26&mtdsg_no=XXVI-9&src=IND",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "The TPNW status record does not support the claim that Tonga became the 100th State Party; its recorded party count is lower."
    },

    "c-08": {
    "verdict": "supported",
    "confidence": "0.99",
    "primary_source": "https://treaties.un.org/pages/ViewDetails.aspx?chapter=26&mtdsg_no=XXVI-8&src=IND",
    "reasoning": "The UN Treaty Collection records 24 December 2014 as the Arms Trade Treaty's entry-into-force date."
    },

    "c-09": {
    "verdict": "supported",
    "confidence": "0.99",
    "primary_source": "https://treaties.un.org/pages/viewdetails.aspx?chapter=18&mtdsg_no=xviii-10&src=ind",
    "reasoning": "The Rome Statute entered into force on 1 July 2002, as specified in Article 126."
    },

    "c-10": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/doc/Publication/CN/2025/CN.71.2025-Eng.pdf",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "The United States submitted a second withdrawal notification in 2025, effective 27 January 2026, so the claim that it withdrew only once is incorrect."
    },

    "c-11": {
        "verification_status": "Completed",
        "primary_source": "https://www.wto.org/english/thewto_e/acc_e/a1_timor_leste_e.htm",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "The WTO records 30 August 2024 as Timor-Leste's accession date."
    },

    "c-12": {
        "verification_status": "Completed",
        "primary_source": "No publicly available primary document located; claim relies on anonymous trade diplomats.",
        "verdict": "unverifiable",
        "confidence": "0.85",
        "reasoning": "No public primary document establishes the alleged private views of delegations at the closed-door session."
    },

    "c-13": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/pages/viewdetails.aspx?chapter=18&mtdsg_no=xviii-10&src=ind",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "The UN Treaty Collection records the United States' signature on 31 December 2000 and no subsequent ratification."
    },

    "c-14": {
        "verification_status": "Completed",
        "primary_source": "https://www.nato.int/en/about-us/organization/nato-member-countries",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "Finland joined NATO in 2023, but Sweden joined on 7 March 2024."
    },

    "c-15": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/pages/ViewDetails.aspx?chapter=26&clang=_en&mtdsg_no=XXVI-9&src=TREATY",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "The UN Treaty Collection confirms that the TPNW entered into force on 22 January 2021."
    },

    "c-16": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/doc/Publication/CN/2026/CN.269.2026-Eng.pdf",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "The UN depositary notification records Tonga's action as accession, not signature followed by ratification."
    },

    "c-17": {
        "verification_status": "Completed",
        "primary_source": "https://www.thearmstradetreaty.org/treaty-status",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "The treaty status record distinguishes 130 signatories from 118 States Parties."
    },

    "c-18": {
        "verification_status": "Completed",
        "primary_source": "https://www.un.org/en/ga/fifth/81/PPB2027_combined%20fascicles.pdf",
        "verdict": "unverifiable",
        "confidence": "0.85",
        "reasoning": "The available budget documentation does not establish a specific reduction in staff assigned to the treaty depositary section."
    },

    "c-19": {
    "verdict": "contradicted",
    "confidence": "0.99",
    "primary_source": "https://treaties.un.org/Pages/ViewDetails.aspx?chapter=21&clang=_en&mtdsg_no=XXI-10&src=TREATY",
    "reasoning": "Article 68(1) of the BBNJ Agreement specifies 120 days after the deposit of the 60th instrument, not 60 days."
    },

    "c-20": {
    "verdict": "supported",
    "confidence": "0.99",
    "primary_source": "https://treaties.un.org/doc/Publication/CN/2019/CN.314.2019-Eng.pdf",
    "reasoning": "The 2019 US communication states that the United States did not intend to become a party to the Arms Trade Treaty and considered itself free of legal obligations arising from its signature."
    },

    "c-21": {
        "verification_status": "Completed",
        "primary_source": "https://www.wto.org/english/thewto_e/countries_e/comoros_e.htm",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "Comoros became the WTO's 165th member, not its 166th member."
    },

    "c-22": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/Pages/showDetails.aspx?objid=0800000280458f37",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "The UN Treaty Collection records 4 November 2016 as the Paris Agreement's entry-into-force date."
    },

    "c-23": {
        "verification_status": "Completed",
        "primary_source": "No publicly accessible IAEA primary document located establishing the alleged confidential annex and timetable.",
        "verdict": "unverifiable",
        "confidence": "0.85",
        "reasoning": "No publicly accessible primary document establishes the alleged confidential annex or its verification timetable."
    },

    "c-24": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/Pages/ViewDetails.aspx?chapter=18&mtdsg_no=XVIII-10&src=IND",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "The UN Treaty Collection records Russia's signature on 13 September 2000 and no subsequent ratification."
    },

    "c-25": {
        "verification_status": "Completed",
        "primary_source": "https://www.nato.int/en/news-and-events/articles/news/2020/03/27/north-macedonia-joins-nato-as-30th-ally",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "NATO confirms North Macedonia became its 30th member on 27 March 2020."
    },

    "c-26": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/pages/ViewDetails.aspx?chapter=26&mtdsg_no=XXVI-9&src=TREATY",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "The UN Treaty Collection records 96 signatories but 75 States Parties."
    },

    "c-27": {
        "verification_status": "Completed",
        "primary_source": "No publicly accessible official conference document located establishing the alleged private circulation and withdrawal.",
        "verdict": "unverifiable",
        "confidence": "0.85",
        "reasoning": "Available official conference records do not establish the alleged private circulation and withdrawal of draft text."
    },

    "c-28": {
        "verification_status": "Completed",
        "primary_source": "https://treaties.un.org/Pages/ViewDetails.aspx?chapter=21&clang=_en&mtdsg_no=XXI-10&src=TREATY",
        "verdict": "contradicted",
        "confidence": "0.99",
        "reasoning": "The UN Treaty Collection status record shows 145 signatories, not 117; the claim confuses the recorded number of signatories."
    },

    "c-29": {
        "verification_status": "Completed",
        "primary_source": "https://transcripts.un.org/en/asset/k1w/k1wlan319d",
        "verdict": "unverifiable",
        "confidence": "0.85",
        "reasoning": "The available transcript discusses preparation of the BBNJ negotiating text but does not establish the number of closed and open drafting committee sessions."
    },

    "c-30": {
        "verification_status": "Completed",
        "primary_source": "https://www.nato.int/en/news-and-events/articles/news/2017/06/05/montenegro-joins-nato-as-29th-ally",
        "verdict": "supported",
        "confidence": "0.99",
        "reasoning": "NATO confirms Montenegro joined on 5 June 2017 as its 29th member."
    }

}


# Step 4: Update the inventory
for claim_id, values in updates.items():

    matching_rows = df["claim_id"] == claim_id

    if not matching_rows.any():
        print(f"Warning: {claim_id} not found in inventory.")
        continue

    for column, value in values.items():
        df.loc[matching_rows, column] = value
# Validate the research inventory
print("\n========== VALIDATION ==========")

print("Total claims:", len(df))
print("Unique claim IDs:", df["claim_id"].nunique())
print("Missing verdicts:", (df["verdict"] == "").sum())
print("Missing confidence:", (df["confidence"] == "").sum())
print("Missing reasoning:", (df["reasoning"] == "").sum())

valid_verdicts = {"supported", "contradicted", "unverifiable"}

invalid_verdicts = df[~df["verdict"].isin(valid_verdicts)]

print("Invalid verdicts:", len(invalid_verdicts))

# Step 5: Save the updated inventory
df.to_csv(file_path, index=False)


# Step 6: Display updated records
print("\n========== UPDATED RESEARCH INVENTORY ==========\n")

print(
    df[
        [
            "claim_id",
            "verification_status",
            "verdict",
            "confidence",
            "reasoning"
        ]
    ].to_string(index=False)
)

print("\nTotal claims updated:", len(updates))
print("\nInventory saved successfully!")