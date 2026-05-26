import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="Banking Management System", page_icon="🛒")

st.title("🏦 Banking Management System")

menu = st.sidebar.selectbox(
    "📌 Navigation Menu",
    ["📋 View Accounts", "➕ Add Account", "✏ Update Account", "🗑 Delete Account"]
)

# ---------------- VIEW PRODUCTS ----------------
if menu == "📋 View Accounts":

    st.subheader("🧾 Available Accounts")

    response = requests.get(f"{API_URL}/accounts")

    if response.status_code == 200:
        data = response.json()

        if len(data) == 0:
            st.warning("⚠ No accounts found in the database")
        else:
            df = pd.DataFrame(data)
            columns = ["id", "account_holder", "account_type", "balance"]
            df = df[[col for col in columns if col in df.columns]]
            st.dataframe(df.sort_values("id"),hide_index=True)

    else:
        st.error("❌ Failed to fetch accounts from API")


# ---------------- ADD Account ----------------
elif menu == "➕ Add Account":

    st.subheader("➕ Add New Account")

    account_holder = st.text_input("🏷 Account Holder Name")
    account_type = st.text_input("Account type")
    balance = st.number_input("💰 Available Balance", min_value=0.0)

    if st.button("✅ Add New Account"):

        if account_holder.strip() == "":
            st.warning("⚠ Account Name cannot be empty")
        elif account_type.strip() == "":
            st.warning("⚠ Account type cannot be empty")
        elif balance <= 0:
            st.warning("⚠ balance must be greater than 0")
        else:
            payload = {
                "account_holder": account_holder,
                "account_type": account_type,
                "balance": balance
            }

            response = requests.post(f"{API_URL}/accounts/", json=payload)

            if response.status_code == 200:
                st.success("🎉 Account Added Successfully!")
                st.balloons()
            else:
                st.error("❌ Failed to add Account")


# ---------------- UPDATE PRODUCT ----------------
elif menu == "✏ Update Account":

    st.subheader("✏ Update Existing Account")

    account_id = st.number_input("🔢 Enter Account ID", min_value=1)
    account_holder = st.text_input("🏷 New Account Name")
    account_type = st.text_input("📝 New Account type")
    balance = st.number_input("💰 New  balance", min_value=0.0)

    if st.button("🚀 Update Account"):

        if account_holder.strip() == "":
            st.warning("⚠ Account Name cannot be empty")
        elif account_type.strip() == "":
            st.warning("⚠ Account type cannot be empty")
        elif balance <= 0:
            st.warning("⚠ balance must be greater than 0")
        else:
            payload = {
                "account_holder": account_holder,
                "account_type": account_type,
                "balance": balance
            }

            response = requests.put(f"{API_URL}/accounts/{account_id}", json=payload)

            if response.status_code == 200:
                st.success("✅ Account Updated Successfully!")
            else:
                st.error("❌ Account not found or update failed")


# ---------------- DELETE PRODUCT ----------------
elif menu == "🗑 Delete Account":

    st.subheader("🗑 Delete Account")

    account_id = st.number_input("🔢 Enter Account ID to Delete", min_value=1)

    if st.button("❌ Delete Account"):

        response = requests.delete(f"{API_URL}/accounts/{account_id}")

        if response.status_code == 200:
            st.success("🗑 Account Deleted Successfully!")
        else:
            st.error("❌ Account not found or deletion failed")
