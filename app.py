import streamlit as st
import pandas as pd

df = pd.read_csv("hackher_sme_simulated_dataset.csv")

st.set_page_config(
    page_title="HackHer",
    page_icon="🛡️",
    layout="wide"
)
st.title("SME Cyber Resilience Dashboard")

st.write(
    "Helping small businesses understand their cybersecurity "
    "risks and strengthen their security posture."
)

with st.sidebar:
    st.title("🛡️ HackHer")
    st.write("SME Cyber Resilience Dashboard")

    st.divider()

    st.subheader("About")
    st.write(
        "HackHer helps small businesses understand "
        "their cybersecurity posture and identify "
        "areas for improvement."
    )

    st.subheader("Assessment")
    st.write("5 key cybersecurity controls")

    st.caption("Prototype — hackathon demonstration")

st.header("Cybersecurity Assessment")



st.subheader("1. Multi-factor authentication (MFA)")

mfa = st.selectbox(
    "Do employees use multi-factor authentication (MFA), such as an authentication app or verification code, when accessing important business accounts?",
    ["Yes", "No", "Not sure"]
)



st.subheader("2. Software updates")
updates = st.selectbox(
    "Does your business regularly install updates for its computers, phones and business applications?",
    ["Yes", "No", "Not sure"]
)

st.subheader("3. Backup and recovery")
backups = st.selectbox(
    "Does your business regularly back up important information and check that it can be restored?",
    ["Yes", "No", "Not sure"]
)

st.subheader("4. Access control")
access = st.selectbox(
    "Does your business regularly check which employees can access important systems and information, and remove access when it is no longer needed?",
    ["Yes", "No", "Not sure"]
)

st.subheader("5. Incident response")
incident_plan = st.selectbox(
    "Does your business have a plan explaining what employees should do and who they should contact if a cyberattack happens?",
    ["Yes", "No", "Not sure"]
)

st.header("Your Cybersecurity Posture")

score = 0

answers = [mfa, updates, backups, access, incident_plan]

for answer in answers:
    if answer == "Yes":
        score += 2
    elif answer == "Not sure":
        score += 1

st.metric("Your Cybersecurity Score", f"{score}/10")



if score >= 8:
    st.success("Good cybersecurity posture")
elif score >= 6:
    st.info("Moderate cybersecurity posture")
elif score >= 4:
    st.warning("Your cybersecurity posture needs improvement")
else:
    st.error("High cybersecurity risk")
st.progress(score / 10)

with st.expander("How is this score calculated?"):
    st.write("""
    HackHer assesses five cybersecurity controls.

    Each control is scored as follows:

    - Yes = 2 points
    - Not sure = 1 point
    - No = 0 points

    The maximum score is 10.

    A higher score indicates that more security
    controls are reported as implemented.

    This is an initial self-assessment, not a
    formal security audit or certification.
    """)
st.header("Recommended Actions")

recommendations = {
    "mfa": [
        "Enable multi-factor authentication on important business accounts.",
        "Encourage employees to use authentication apps and provide basic training."
    ],
    "updates": [
        "Enable automatic updates wherever possible.",
        "Establish a regular update schedule and install security patches promptly."
    ],
    "backups": [
        "Establish a regular backup schedule.",
        "Store backups securely and regularly test whether they can be restored."
    ],
    "access": [
        "Review employee access permissions.",
        "Remove unnecessary access when employees leave or change roles."
    ],
    "incident_plan": [
        "Develop an incident response plan.",
        "Provide employee training and practise the response procedures."
    ]
}

for key, answer in zip(
    ["mfa", "updates", "backups", "access", "incident_plan"],
    answers
):
    if answer != "Yes":
        with st.expander(f"Recommendation: {key.replace('_', ' ').title()}"):
            for action in recommendations[key]:
                st.write("•", action)

if mfa != "Yes":
    st.write("•", recommendations["mfa"])

if updates != "Yes":
    st.write("•", recommendations["updates"])

if backups != "Yes":
    st.write("•", recommendations["backups"])

if access != "Yes":
    st.write("•", recommendations["access"])

if incident_plan != "Yes":
    st.write("•", recommendations["incident_plan"])


st.header("SME Cybersecurity Insights")

st.caption("Based on 20 simulated SME assessments — not real UK statistics.")
st.info(
    "This dataset contains simulated SME assessments "
    "for demonstration purposes. It is not representative "
    "of the UK SME population."
)
# Calculate the average SME score
average_score = df["Total_Score"].mean()

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Your Business Score",
        f"{score}/10"
    )

with col2:
    st.metric(
        "Average SME Score",
        f"{average_score:.1f}/10"
    )

difference = score - average_score

if difference > 0:
    st.success(
        f"Your business scores {difference:.1f} points "
        "above the simulated SME average."
    )
elif difference < 0:
    st.warning(
        f"Your business scores {abs(difference):.1f} points "
        "below the simulated SME average."
    )
else:
    st.info("Your business matches the simulated SME average.")

# Show the distribution of risk categories
st.subheader("SME Risk Distribution")

risk_counts = df["Risk_Category"].value_counts()

st.bar_chart(risk_counts)

# Compare the five cybersecurity controls
st.subheader("Average Score by Security Control")

control_averages = df[
    [
        "MFA_Score",
        "Software_Updates_Score",
        "Backups_Score",
        "Access_Reviews_Score",
        "Incident_Response_Score"
    ]
].mean()

control_averages.index = [
    "MFA",
    "Software Updates",
    "Backups",
    "Access Reviews",
    "Incident Response"
]

st.bar_chart(control_averages)

weakest_control = control_averages.idxmin()
weakest_score = control_averages.min()

st.subheader("Area Requiring Most Attention")

st.warning(
    f"{weakest_control} has the lowest average score "
    f"({weakest_score:.2f}/2) across the simulated SMEs."
)


insights = {
    "MFA": "Encourage businesses to enable multi-factor authentication on important accounts.",
    "Software Updates": "Encourage businesses to install security updates regularly.",
    "Backups": "Encourage businesses to schedule backups and test recovery.",
    "Access Reviews": "Encourage businesses to review employee permissions regularly.",
    "Incident Response": "Encourage businesses to create an incident response plan and establish emergency contacts."
}

st.write("**Suggested priority:**")
st.write(insights[weakest_control])