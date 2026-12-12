import streamlit as st


# Display an animated illustration of earthquake depth.
def earthquake_visual(depth):

    positions = {
        "Shallow": 32,
        "Intermediate": 55,
        "Deep": 80
    }

    position = positions.get(depth, 32)

    st.html(f"""
    <style>

    .earth-box {{
        position: relative;
        height: 180px;
        overflow: hidden;
        border-radius: 20px;
        border: 1px solid #243B5E;
        background: linear-gradient(
            180deg, #101F38, #060D1B
        );
    }}

    .earth-grid {{
        position: absolute;
        inset: 0;
        background-image:
            linear-gradient(#82B5FF12 1px, transparent 1px),
            linear-gradient(90deg, #82B5FF12 1px, transparent 1px);
        background-size: 30px 30px;
    }}

    .earth-layer {{
        position: absolute;
        width: 140%;
        height: 180px;
        left: -20%;
        border-radius: 50%;
        border-top: 1px solid #82B5FF66;
    }}

    .epicentre {{
        position: absolute;
        left: 55%;
        top: {position}%;
        width: 14px;
        height: 14px;
        background: #74F1D9;
        border-radius: 50%;
        transform: translate(-50%, -50%);
        box-shadow: 0 0 22px 8px #74F1D980;
    }}

    .wave {{
        position: absolute;
        inset: 0;
        border: 1px solid #74F1D9;
        border-radius: 50%;
        animation: seismic 3s infinite ease-out;
    }}

    @keyframes seismic {{
        0% {{
            transform: scale(1);
            opacity: 1;
        }}
        100% {{
            transform: scale(10);
            opacity: 0;
        }}
    }}

    .earth-label {{
        position: absolute;
        top: 15px;
        left: 20px;
        font-size: 11px;
        letter-spacing: 3px;
        color: #82B5FF;
    }}

    @media (prefers-reduced-motion: reduce) {{
        .wave {{
            animation: none;
        }}
    }}

    </style>

    <div class="earth-box">

        <div class="earth-grid"></div>

        <div class="earth-label">
            SEISMIC DEPTH • ILLUSTRATION
        </div>

        <div class="earth-layer" style="top:23%"></div>
        <div class="earth-layer" style="top:30%"></div>
        <div class="earth-layer" style="top:37%"></div>
        <div class="earth-layer" style="top:44%"></div>
        <div class="earth-layer" style="top:51%"></div>
        <div class="earth-layer" style="top:58%"></div>
        <div class="earth-layer" style="top:65%"></div>
        <div class="earth-layer" style="top:72%"></div>
        <div class="earth-layer" style="top:79%"></div>
        <div class="earth-layer" style="top:86%"></div>

        <div class="epicentre">
            <div class="wave"></div>
            <div class="wave" style="animation-delay:1s"></div>
            <div class="wave" style="animation-delay:2s"></div>
        </div>

    </div>
    """)