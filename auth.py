import streamlit as st
from database import Database

db = Database()

def login_page():
    """Display login page"""
    st.markdown("<h1 style='text-align: center;'>🚗 AI Co-Pilot Login</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Real-Time Driving Decision Agent</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.subheader("Login to Dashboard")
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("Login", use_container_width=True):
                if username and password:
                    if db.verify_user(username, password):
                        st.session_state.authenticated = True
                        st.session_state.username = username
                        st.rerun()
                    else:
                        st.error("Invalid username or password")
                else:
                    st.warning("Please enter username and password")
        
        with col_btn2:
            if st.button("Sign Up", use_container_width=True):
                st.session_state.show_signup = True
                st.rerun()

def signup_page():
    """Display signup page"""
    st.markdown("<h1 style='text-align: center;'>🚗 AI Co-Pilot Sign Up</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>Create Your Account</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.subheader("Create New Account")
        username = st.text_input("Username", key="signup_username")
        password = st.text_input("Password", type="password", key="signup_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="signup_confirm")
        
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("Create Account", use_container_width=True):
                if username and password and confirm_password:
                    if password == confirm_password:
                        if len(password) >= 6:
                            if db.create_user(username, password):
                                st.success("Account created successfully! Please login.")
                                st.session_state.show_signup = False
                                st.rerun()
                            else:
                                st.error("Username already exists")
                        else:
                            st.warning("Password must be at least 6 characters")
                    else:
                        st.error("Passwords do not match")
                else:
                    st.warning("Please fill all fields")
        
        with col_btn2:
            if st.button("Back to Login", use_container_width=True):
                st.session_state.show_signup = False
                st.rerun()

def check_authentication():
    """Check if user is authenticated"""
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'show_signup' not in st.session_state:
        st.session_state.show_signup = False
    
    if not st.session_state.authenticated:
        if st.session_state.show_signup:
            signup_page()
        else:
            login_page()
        return False
    return True

def logout():
    """Logout user"""
    st.session_state.authenticated = False
    st.session_state.username = None
    st.rerun()
