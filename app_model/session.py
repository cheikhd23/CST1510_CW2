import streamlit as st


# I use this function to initialise the user's session.
def init_session():
    # Style Streamlit's existing sidebar toggle as a hamburger menu.
    st.html("""
        <style>
        :is(button[data-testid="stExpandSidebarButton"],
            [data-testid="stExpandSidebarButton"] button) {
            position: relative;
        }
        [data-testid="stExpandSidebarButton"] span {
            opacity: 0;
        }
        :is(button[data-testid="stExpandSidebarButton"],
            [data-testid="stExpandSidebarButton"] button)::after {
            content: "";
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            width: 17px;
            height: 2px;
            border-radius: 2px;
            background: currentColor;
            box-shadow: 0 -5px currentColor, 0 5px currentColor;
            pointer-events: none;
        }
        </style>
    """)

    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
        st.session_state["username"] = ""
        st.session_state["role"] = ""


# Save the user's information after a successful login.
def log_in(username, role):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role


# Clear the session when the user logs out.
def log_out():
    st.session_state.clear()
    init_session()


# Protect pages that require authentication.
def require_login():
    init_session()

    if not st.session_state["logged_in"]:
        st.warning("Please log in to access BENEATH.")
        st.page_link("main.py", label="Go to login")
        st.stop()

    st.sidebar.caption("Logged in as")
    st.sidebar.text(st.session_state["username"])