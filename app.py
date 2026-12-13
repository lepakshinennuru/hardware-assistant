
import streamlit as st

from ai_assistant import (
    answer_hardware_question,
    reset_conversation
)

from system_tools import get_all_hardware_info


st.set_page_config(
    page_title="Hardware Q&A Assistant",
    page_icon="💻",
    layout="wide"
)


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "hardware" not in st.session_state:
    st.session_state.hardware = get_all_hardware_info()


st.title("💻 Hardware Q&A Assistant")

st.caption(
    "Ask questions about your laptop's CPU, RAM, "
    "storage, GPU and operating system."
)


# Hardware dashboard
with st.sidebar:

    st.header("🖥️ Hardware Dashboard")

    if st.button("🔄 Refresh Hardware Information"):
        st.session_state.hardware = get_all_hardware_info()

    hardware = st.session_state.hardware

    # CPU
    st.subheader("Processor")

    st.write(hardware["cpu"]["processor"])

    st.metric(
        "CPU Usage",
        f'{hardware["cpu"]["cpu_usage_percent"]}%'
    )

    st.write(
        f'Physical cores: {hardware["cpu"]["physical_cores"]}'
    )

    st.write(
        f'Logical cores: {hardware["cpu"]["logical_cores"]}'
    )

    st.divider()

    # RAM
    st.subheader("Memory")

    st.metric(
        "Total RAM",
        f'{hardware["memory"]["total_gb"]} GB'
    )

    st.metric(
        "Available RAM",
        f'{hardware["memory"]["available_gb"]} GB'
    )

    st.progress(
        hardware["memory"]["used_percent"] / 100
    )

    st.write(
        f'Memory usage: {hardware["memory"]["used_percent"]}%'
    )

    st.divider()

    # Disk
    st.subheader("Storage")

    st.code(
        hardware["disk"]["block_devices"],
        language="text"
    )

    st.divider()

    # GPU
    st.subheader("Graphics Hardware")

    st.code(
        hardware["gpu"],
        language="text"
    )

    st.divider()

    # Operating system
    st.subheader("Operating System")

    st.write(
        hardware["operating_system"]["system"]
    )

    st.write(
        hardware["operating_system"]["release"]
    )

    st.divider()

    # Clear conversation
    if st.button("🗑️ Clear Conversation", use_container_width=True):

        st.session_state.messages = []

        reset_conversation()

        st.rerun()


# Main chat area
st.subheader("Ask Your Hardware Assistant")

# Display conversation history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# Chat input
question = st.chat_input(
    "Ask something about your laptop..."
)


if question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Analyzing your hardware..."):

            answer = answer_hardware_question(question)

        st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )
