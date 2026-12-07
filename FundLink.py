import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(
    page_title="WealthBridge - Investing Made Simple",
    layout="wide"
)


st.sidebar.title("WealthBridge")
page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Create Account",
        "Risk Profile",
        "Managers & Funds",
        "Deposit Funds",
        "Track Investments",
        "Investing Knowledge",
        "Documents",
        "Support"
    ]
)


if "balance" not in st.session_state:
    st.session_state.balance = 25000

if "risk_level" not in st.session_state:
    st.session_state.risk_level = "Not Calculated"


if page == "Home":
    st.title("WealthBridge")
    st.subheader("Invest with South Africa's top money managers")

    st.markdown("""
    ### What We Do
    WealthBridge helps everyday people:
    - Save money
    - Invest effortlessly
    - Access top-performing money managers
    - Build long-term wealth

    ### Why WealthBridge?
    - Beginner-friendly investing
    - Automated recurring investments
    - Personalized fund recommendations
    - Track investments in real time
    """)

    st.success("Start your wealth journey today.")

    st.video("https://www.youtube.com/watch?v=2ePf9rue1Ao")



elif page == "Create Account":
    st.title("Create Account")

    with st.form("signup_form"):
        first_name = st.text_input("First Name")
        surname = st.text_input("Surname")
        email = st.text_input("Email")
        phone = st.text_input("Phone Number")
        password = st.text_input("Password", type="password")

        submitted = st.form_submit_button("Create Account")

        if submitted:
            st.success(f"Welcome to WealthBridge, {first_name}!")
            st.info("Proceed to the Risk Profile section.")



elif page == "Risk Profile":
    st.title("Risk Profile Assessment")

    st.markdown("Answer the questions below to help us identify funds aligned with your risk appetite.")

    age = st.slider("What is your age?", 18, 70, 25)

    investment_goal = st.selectbox(
        "What is your primary investment goal?",
        ["Sustainable long-term growth", "Balanced Growth", "Aggressive Growth"]
    )

    market_drop = st.selectbox(
        "How would you react if your portfolio dropped 20%?",
        [
            "Sell immediately",
            "Wait patiently",
            "Invest more"
        ]
    )

    investment_period = st.selectbox(
        "How long do you plan to invest?",
        ["1-2 years", "3-5 years", "5+ years"]
    )

    if st.button("Calculate Risk Profile"):
        score = 0

        if investment_goal == "Aggressive Growth":
            score += 2
        elif investment_goal == "Balanced Growth":
            score += 1

        if market_drop == "Invest more":
            score += 2
        elif market_drop == "Wait patiently":
            score += 1

        if investment_period == "5+ years":
            score += 2
        elif investment_period == "3-5 years":
            score += 1

        if score <= 2:
            risk = "Conservative"
        elif score <= 4:
            risk = "Balanced"
        else:
            risk = "Aggressive"

        st.session_state.risk_level = risk

        st.success(f"Your risk profile is: {risk}")

        if risk == "Conservative":
            st.info("Recommended: Stable income and balanced funds")

        elif risk == "Balanced":
            st.info("Recommended: Diversified balanced growth funds")

        else:
            st.info("Recommended: High-growth equity funds")



elif page == "Managers & Funds":
    st.title("Top Money Managers")

    st.metric("Account Balance", f"ZAR {st.session_state.balance:,.2f}")
    st.metric("Risk Profile", st.session_state.risk_level)

    managers = pd.DataFrame({
        "Manager": [
            "Allan Gray",
            "Sygnia",
            "Ninety One",
            "Coronation",
            "Satrix"
        ],
        "Quarterly Return (%)": [14.2, 12.5, 11.8, 10.9, 15.4],
        "Risk Level": [
            "Balanced",
            "Aggressive",
            "Balanced",
            "Conservative",
            "Aggressive"
        ]
    })

    st.dataframe(managers, use_container_width=True)

    fig = px.bar(
        managers,
        x="Manager",
        y="Quarterly Return (%)",
        title="Manager Performance"
    )

    st.plotly_chart(fig, use_container_width=True)

    selected_manager = st.selectbox(
        "Select a Money Manager",
        managers["Manager"]
    )

    investment_amount = st.number_input(
        "Enter investment amount (ZAR)",
        min_value=100,
        step=100
    )

    if st.button("Invest Now"):
        if investment_amount <= st.session_state.balance:
            st.session_state.balance -= investment_amount
            st.success(
                f"Congratulations! You invested ZAR {investment_amount:,.2f} with {selected_manager}."
            )
        else:
            st.error("Insufficient balance.")



elif page == "Deposit Funds":
    st.title("💳 Deposit Funds")

    deposit_method = st.radio(
        "Choose Deposit Method",
        [
            "Instant EFT",
            "Debit/Credit Card",
            "Monthly Debit Order"
        ]
    )

    deposit_amount = st.number_input(
        "Deposit Amount (ZAR)",
        min_value=100,
        step=100
    )

    if deposit_method == "Monthly Debit Order":
        st.subheader("Debit Order Details")

        name = st.text_input("Bank Name")
        account_number = st.text_input("Account Number")
        expiry_date = st.text_input("Expiry Date")
        cvv = st.text_input("CVV")
        
        debit_day = st.slider("Select monthly debit day", 1, 28, 1)

    if st.button("Deposit Funds"):
        st.session_state.balance += deposit_amount
        st.success(f"ZAR {deposit_amount:,.2f} deposited successfully.")



elif page == "Track Investments":
    st.title("Portfolio Tracking")

    portfolio_data = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Portfolio Value": [10000, 10500, 11200, 11800, 12100, 13000]
    })

    fig = px.line(
        portfolio_data,
        x="Month",
        y="Portfolio Value",
        title="Portfolio Growth"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.metric("Current Portfolio Value", "ZAR 13,000")
    st.metric("Overall Return", "+30%")

    if st.button("Withdraw Funds"):
        st.warning("Withdrawal request submitted.")



elif page == "Investing Knowledge":
    st.title("Investing Knowledge")

    st.markdown("""
    ## Beginner Investing Tips

    ### 1. Invest Long Term
    Staying invested for longer periods without taking out funds usually produces better returns.

    ### 2. Diversification Matters
    Never put all your money into one investment.

    ### 3. Emotional Investing Is Dangerous
    Markets fluctuate. Long-term discipline is important. Overraction to market fluctuations generally      leads to underperformance.

    ### 4. Consistency Beats Timing
    Investing monthly can outperform trying to predict markets.
    """)

    st.link_button(
        "Learn More About Investing",
        "https://www.investopedia.com"
    )



elif page == "Documents":
    st.title("Upload Documents")

    uploaded_file = st.file_uploader(
        "Upload ID / Proof of Address / Bank Statement",
        type=["pdf", "png", "jpg", "jpeg"]
    )

    if uploaded_file:
        st.success("Document uploaded successfully.")



elif page == "Support":
    st.title("Support")

    st.markdown("""
    ### Contact Us

     Email: smartfinx1@gmail.com

     WhatsApp/ messaging: +27 79 526 1752

    Operating Hours:
    Monday - Friday
    08:00 - 17:00
    """)

    user_message = st.text_area("Send us a message")

    if st.button("Submit"):
        st.success("Your message has been sent successfully.")


