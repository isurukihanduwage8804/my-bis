import streamlit as st

# Page configuration
st.set_page_config(page_title="User Portal", layout="centered")

# Simple Session State to store user info (In a real app, use a database)
if 'users' not in st.session_state:
    st.session_state['users'] = {}
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

def login_form():
    st.title("Login Form")
    with st.form("login"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")
        
        if submit:
            if username in st.session_state['users'] and st.session_state['users'][username] == password:
                st.session_state['logged_in'] = True
                st.success("සාර්ථකව Login විය!")
                st.rerun()
            else:
                st.error("Username හෝ Password වැරදියි.")

def signup_form():
    st.title("Sign Up (ලියාපදිංචි වන්න)")
    with st.form("signup"):
        new_user = st.text_input("නව Username එකක් ඇතුළත් කරන්න")
        new_pass = st.text_input("නව Password එකක් ඇතුළත් කරන්න", type="password")
        signup_submit = st.form_submit_button("Sign Up")
        
        if signup_submit:
            if new_user and new_pass:
                st.session_state['users'][new_user] = new_pass
                st.success(f"ලියාපදිංචිය සාර්ථකයි! දැන් Login වන්න. \n\nUsername: {new_user} \nPassword: {new_pass}")
            else:
                st.warning("කරුණාකර සියලු විස්තර පුරවන්න.")

def data_entry_form():
    st.title("User Details Form")
    st.write(f"ආයුබෝවන්!")
    
    with st.form("details_form"):
        name = st.text_input("නම (Name)")
        address = st.text_area("ලිපිනය (Address)")
        age = st.number_input("වයස (Age)", min_value=1, max_value=100)
        
        # Simple Logic-based Captcha
        st.write("---")
        st.write("Security Check:")
        num1, num2 = 5, 3
        captcha_ans = st.number_input(f"{num1} + {num2} කීයද?", step=1)
        
        submit_details = st.form_submit_button("Submit Data")
        
        if submit_details:
            if captcha_ans == (num1 + num2):
                st.success("දත්ත සාර්ථකව ඇතුළත් කළා!")
                st.write(f"නම: {name}")
                st.write(f"ලිපිනය: {address}")
                st.write(f"වයස: {age}")
            else:
                st.error("Captcha එක වැරදියි. නැවත උත්සාහ කරන්න.")

# Main Logic
if not st.session_state['logged_in']:
    tab1, tab2 = st.tabs(["Login", "Sign Up"])
    with tab1:
        login_form()
    with tab2:
        signup_form()
else:
    if st.button("Logout"):
        st.session_state['logged_in'] = False
        st.rerun()
    data_entry_form()
