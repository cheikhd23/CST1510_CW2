from pathlib import Path
from app_model.records import load_csv
import streamlit as st
from contextlib import closing

from app_model.db import connect_database
from app_model.schema import create_user_table
from visuals import earthquake_visual
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user


# Set up my BENEATH web application.
st.set_page_config(
    page_title="BENEATH | Earthquake Explorer",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialise the user's session.
init_session()

# Create the database tables when the app starts.
with closing(connect_database()) as conn:
    create_user_table(conn)

    # Check if the earthquake records table already exists.
    table = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type='table' AND name='records'"
    ).fetchone()

    # Load my earthquake dataset on the first launch.
    if table is None:
        load_csv(conn, Path(__file__).parent / "DATA" / "raw.csv")
# Show the home page when the user is logged in.
if st.session_state["logged_in"]:

    st.title("BENEATH")

    st.success("You have successfully logged in.")

    st.subheader("Welcome back!")
    st.text(st.session_state["username"])

    st.caption("Account role")
    st.text(st.session_state["role"])

    if st.button(
        "Log out",
        icon=":material/logout:",
        type="primary"
    ):
        log_out()
        st.rerun()

    st.stop()


# Custom styling for the login interface.
st.html("""
<style>

.block-container {
    padding-top: 2.5rem;
    max-width: 1400px;
}

.brand {
    font-size: 22px;
    font-weight: 700;
    letter-spacing: 7px;
    color: #74F1D9;
}

.hero {
    font-family: Georgia, serif;
    font-size: clamp(38px, 4.5vw, 72px);
    line-height: 1.1;
    letter-spacing: -2px;
    margin-top: 20px;
    margin-bottom: 15px;
    color: #F0F5FF;
}

.accent {
    color: #82B5FF;
    font-style: italic;
}

.description {
    font-size: 16px;
    color: #A1B1CB;
    line-height: 1.7;
    margin-bottom: 25px;
}

.st-key-login_card {
    background: linear-gradient(145deg, #101F38, #0C162B);
    border: 1px solid #2A4164;
    border-radius: 24px;
    padding: 32px;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.25);
}

.st-key-login_card button:hover {
    transition: 0.3s ease;
    transform: translateY(-2px);
}

@media (min-width: 1000px) and (max-height: 780px) {
    .hero { margin: 12px 0 10px; }
    .description { margin-bottom: 0; }
}

</style>
""")



# Divide the page into two sections.
left, right = st.columns(
    [1.2, 1],
    gap="large",
    vertical_alignment="center"
)


# Left section: BENEATH branding.
with left:

    # Embed the waveform as an image so Streamlit keeps the SVG.
    from urllib.parse import quote

    waveform = """
        <svg width="65" height="45" viewBox="0 0 80 45" xmlns="http://www.w3.org/2000/svg">
            <path d="M0 23 H15 L21 15 L27 32 L34 5 L42 40 L49 12 L55 28 L61 23 H80"
                  stroke="#74F1D9" stroke-width="3" stroke-linecap="round"
                  stroke-linejoin="round" fill="none" />
        </svg>
    """
    st.html(f"""
    <div class="brand" style="display:flex; align-items:center; gap:15px;">
        <img width="65" height="45" alt="" src="data:image/svg+xml,{quote(waveform.strip())}">
        BENEATH
    </div>

    <div class="hero">
        Below the surface,<br>
        <span class="accent">the Earth moves.</span>
    </div>

    <div class="description">
        Explore earthquake activity, compare magnitudes
        and discover what happens beneath our planet.
    </div>
    """)

    st.caption("EXPLORE EARTHQUAKE DEPTH")

    depth = st.segmented_control(
        "Earthquake depth",
        ["Shallow", "Intermediate", "Deep"],
        default="Shallow",
        label_visibility="collapsed"
    )
    earthquake_visual(depth)

    if depth == "Shallow":
        st.metric("Example depth", "10 km")
        st.caption("Morocco • Magnitude 4.1")

    elif depth == "Intermediate":
        st.metric("Example depth", "273.6 km")
        st.caption("Japan • Magnitude 5.4")

    elif depth == "Deep":
        st.metric("Example depth", "626.5 km")
        st.caption("Peru • Magnitude 4.3")


# Right section: login and registration.
with right:

    with st.container(key="login_card"):

        st.caption("EARTHQUAKE EXPLORER")

        st.header("Welcome back")

        st.write("Sign in to explore BENEATH.")

        login_tab, register_tab = st.tabs(
            ["Log in", "Register"]
        )

        with login_tab:
            with st.form("login_form", border=False, clear_on_submit=True):
                username = st.text_input(
                    "Username", placeholder="Enter your username"
                )
                password = st.text_input(
                    "Password", type="password", placeholder="Enter your password"
                )
                login_button = st.form_submit_button(
                    "Log in", type="primary", width="stretch",
                    icon=":material/arrow_forward:"
                )

            # Check the password using my Week 10 login function.
            if login_button:
                if not username.strip() or not password:
                    st.warning("Please complete all fields.")
                elif len(password.encode("utf-8")) > 72:
                    st.error("Password is too long. The limit is 72 UTF-8 bytes.")
                else:
                    with closing(connect_database()) as conn:
                        success, message = login_user(conn, username.strip(), password)
                        if success:
                            user = get_user(conn, username.strip())

                    if success:
                        log_in(user[1], user[3])
                        st.rerun()
                    else:
                        st.error(message)

        with register_tab:
            with st.form("register_form", border=False, clear_on_submit=True):
                new_username = st.text_input(
                    "Choose a username", placeholder="Create your username"
                )
                new_password = st.text_input(
                    "Create a password", type="password", placeholder="Minimum 8 characters"
                )
                confirm_password = st.text_input(
                    "Confirm password", type="password", placeholder="Repeat your password"
                )
                register_button = st.form_submit_button(
                    "Create account", type="primary", width="stretch",
                    icon=":material/person_add:"
                )

            # Check both passwords before creating the account.
            if register_button:
                if not new_username.strip() or not new_password or not confirm_password:
                    st.warning("Please complete all fields.")
                elif new_password != confirm_password:
                    st.error("Passwords do not match.")
                elif len(new_password.encode("utf-8")) > 72:
                    st.error("Password is too long. The limit is 72 UTF-8 bytes.")
                else:
                    with closing(connect_database()) as conn:
                        success, message = register_user(
                            conn, new_username.strip(), new_password
                        )

                    if success:
                        st.success(message)
                    else:
                        st.error(message)

        st.divider()
        st.caption("BENEATH  •  CST1510 Coursework 2")
