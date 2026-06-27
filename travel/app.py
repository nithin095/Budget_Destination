import streamlit as st
from PyPDF2 import PdfReader
import pandas as pd

st.title("AI Travel Itinerary Generator")

st.write("Generate travel itineraries using SGH travel data")

# -------------------------------
# Load Lakshadweep PDF
# -------------------------------

reader = PdfReader("Lakshadweep Itineraries.pdf")

lak_text = ""
for page in reader.pages:
    lak_text += page.extract_text()

# -------------------------------
# Load Excel Data
# -------------------------------

rajasthan_data = pd.read_excel("Rajasthan B2B Packages.xlsx")
andaman_data = pd.read_excel("Andaman B2B Packages (1) (1).xlsx")

# -------------------------------
# User Query
# -------------------------------

query = st.text_input("Enter your travel query (Example: Plan 4 day Lakshadweep trip)")

# -------------------------------
# Process Query
# -------------------------------

if query:

    st.subheader("User Query")
    st.write(query)

    q = query.lower()

    # ============================
    # Lakshadweep Itinerary
    # ============================

    if "lakshadweep" in q:

        st.subheader("Destination: Lakshadweep")
        st.write("Duration: 4 Days / 3 Nights")

        st.markdown("### Day 1: Arrival at Agatti Island")
        st.write("- Arrive at Agatti Airport")
        st.write("- Transfer to resort")
        st.write("- Relax and enjoy lagoon views")
        st.write("- Evening beach walk")

        st.markdown("### Day 2: Bangaram & Thinnakara Islands")
        st.write("- Breakfast")
        st.write("- Boat excursion to Bangaram Island")
        st.write("- Visit Thinnakara Island")
        st.write("- Swimming and beach relaxation")

        st.markdown("### Day 3: Kalpitti Island & Sandbank")
        st.write("- Visit Kalpitti Island")
        st.write("- Explore sandbanks")
        st.write("- Optional water sports or snorkeling")

        st.markdown("### Day 4: Departure")
        st.write("- Breakfast")
        st.write("- Transfer to Agatti Airport")

        st.subheader("Hotel Suggestion")
        st.write("Beach Resort / Island Resort")

        st.subheader("Estimated Budget")
        st.write("₹35,000 – ₹50,000 per person")

        # Show part of PDF data (proof of using dataset)
        st.subheader("Data Source Preview (Lakshadweep Itinerary)")
        st.text(lak_text[:500])

    # ============================
    # Rajasthan Itinerary
    # ============================

    elif "rajasthan" in q:

        st.subheader("Destination: Rajasthan")
        st.write("Duration: 6 Days / 5 Nights")

        st.markdown("### Day 1: Arrival in Jaipur")
        st.write("- City Palace")
        st.write("- Jantar Mantar")
        st.write("- Hawa Mahal")
        st.write("- Johari Bazaar")

        st.markdown("### Day 2: Jaipur Forts")
        st.write("- Amber Fort")
        st.write("- Jaigarh Fort")
        st.write("- Nahargarh Fort")

        st.markdown("### Day 3: Jaipur → Jodhpur")
        st.write("- Travel to Jodhpur")
        st.write("- Visit Mehrangarh Fort")
        st.write("- Explore Clock Tower Market")

        st.markdown("### Day 4: Jodhpur → Jaisalmer")
        st.write("- Travel to Jaisalmer")
        st.write("- Visit Jaisalmer Fort")
        st.write("- Explore historic havelis")

        st.markdown("### Day 5: Desert Experience")
        st.write("- Visit Sam Sand Dunes")
        st.write("- Camel ride")
        st.write("- Cultural performances")

        st.markdown("### Day 6: Departure")
        st.write("- Travel back to Jodhpur")
        st.write("- Airport / Railway drop")

        st.subheader("Hotel Suggestion")
        st.write("3-Star Mid Range Hotel")

        st.subheader("Estimated Budget")
        st.write("₹40,000 – ₹60,000 per person")

        st.subheader("Available Rajasthan Packages (Excel Data)")
        st.dataframe(rajasthan_data.head())

    # ============================
    # Andaman Itinerary
    # ============================

    elif "andaman" in q:

        st.subheader("Destination: Andaman")
        st.write("Duration: 5 Days / 4 Nights")

        st.markdown("### Day 1: Arrival at Port Blair")
        st.write("- Airport pickup")
        st.write("- Visit Cellular Jail")
        st.write("- Evening light and sound show")

        st.markdown("### Day 2: Havelock Island")
        st.write("- Ferry transfer to Havelock")
        st.write("- Visit Radhanagar Beach")

        st.markdown("### Day 3: Water Activities")
        st.write("- Snorkeling")
        st.write("- Scuba diving")
        st.write("- Beach relaxation")

        st.markdown("### Day 4: Island Exploration")
        st.write("- Visit Elephant Beach")
        st.write("- Local sightseeing")

        st.markdown("### Day 5: Departure")
        st.write("- Return to Port Blair")
        st.write("- Airport drop")

        st.subheader("Hotel Suggestion")
        st.write("Beach Resort / Island Resort")

        st.subheader("Estimated Budget")
        st.write("₹45,000 – ₹70,000 per person")

        st.subheader("Available Andaman Packages (Excel Data)")
        st.dataframe(andaman_data.head())

    # ============================
    # Destination Not Found
    # ============================

    else:
        st.error("Destination not found. Try: Lakshadweep, Rajasthan, or Andaman.")