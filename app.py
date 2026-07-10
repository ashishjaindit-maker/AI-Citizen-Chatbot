import streamlit as st

st.set_page_config(
    page_title="Delhi Revenue Department AI Citizen Chatbot",
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ Delhi Revenue Department AI Citizen Chatbot")

st.write("Welcome! Ask about Revenue Department services such as Income Certificate, Caste Certificate, Domicile Certificate, Marriage Registration, Mutation, Registry, Arms Licence, etc.")

st.sidebar.title("Available Services")

st.sidebar.write("""
• Income Certificate

• Domicile Certificate

• SC/ST/OBC Certificate

• EWS Certificate

• Birth Certificate

• Death Certificate

• Marriage Registration

• Property Mutation

• Property Registration (Registry)

• Revenue Court

• Grievance

• SDM Office

• Disaster Relief

• Old Age Pension

• Widow Pension

• Disability Pension
""")

question = st.text_input("Ask your Question")

database = {

"income certificate":
"""
Income Certificate

Purpose:
Used for scholarship, admission, EWS, etc.

Documents Required:
• Aadhaar Card
• Address Proof
• Photograph
• Self Declaration

Processing Time:
7-15 Days
""",

"domicile":
"""
Domicile Certificate

Documents Required:
• Aadhaar Card
• Address Proof
• School Certificate

Processing Time:
14 Days
""",

"caste":
"""
SC/ST/OBC Certificate

Documents Required:
• Aadhaar Card
• Address Proof
• Existing Caste Proof
• Family Documents

Processing Time:
15 Days
""",

"obc":
"""
OBC Certificate

Documents Required:
• Aadhaar
• Residence Proof
• Family Details

Processing Time:
15 Days
""",

"ews":
"""
EWS Certificate

Documents Required:
• Aadhaar
• Income Proof
• Property Details
• Self Declaration

Processing Time:
15 Days
""",

"birth":
"""
Birth Certificate

Issued by:
Municipal Authority

Documents:
• Hospital Record
• Parent Identity Proof

Processing Time:
7 Days
""",

"death":
"""
Death Certificate

Documents:
• Medical Certificate
• Aadhaar
• Applicant Identity

Processing Time:
7 Days
""",

"marriage":
"""
Marriage Registration

Documents:
• Aadhaar
• Marriage Photograph
• Marriage Invitation Card
• Witnesses

Processing Time:
15 Days
""",

"mutation":
"""
Property Mutation

Documents:
• Sale Deed
• Aadhaar
• Property Tax Receipt

Processing Time:
30 Days
""",

"registry":
"""
Property Registration

Documents:
• Sale Deed
• Stamp Duty Receipt
• Aadhaar
• PAN Card

Visit:
Sub Registrar Office
""",

"property":
"""
Property Related Services

• Registry
• Mutation
• Valuation
• Stamp Duty
""",

"arms":
"""
Arms Licence

Apply through:
District Magistrate

Documents:
• Aadhaar
• Police Verification
• Identity Proof

Subject to approval.
""",

"revenue court":
"""
Revenue Court

Services:
• Appeal
• Land Dispute
• Partition
• Mutation Appeal

Visit your SDM Office.
""",

"grievance":
"""
Citizen Grievance

Register complaint through:

Delhi e-District Portal

or

Visit SDM Office.
""",

"sdm":
"""
Nearest SDM Office

Visit

https://edistrict.delhigovt.nic.in

or

Contact District Revenue Office.
""",

"pension":
"""
Pension Services

• Old Age Pension

• Widow Pension

• Disability Pension

Apply through e-District Portal.
""",

"old age":
"""
Old Age Pension

Eligibility:
Senior Citizens as per Government Rules.

Apply Online.
""",

"widow":
"""
Widow Pension

Documents:
• Death Certificate
• Aadhaar
• Bank Passbook
""",

"disability":
"""
Disability Pension

Documents:
• Disability Certificate
• Aadhaar
• Bank Account
"""
}

if st.button("Ask"):

    found = False

    for key in database:

        if key in question.lower():

            st.success(database[key])

            found = True

    if not found:

        st.info("""
Sorry, I could not find the requested information.

Try asking:

• Income Certificate

• Domicile

• Caste Certificate

• Marriage Registration

• Registry

• Mutation

• Property

• Pension

• Arms Licence

• Revenue Court
""")