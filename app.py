import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="A Special Question", page_icon="❤️")

# 2. Initialize Session State
# This keeps track of how many times the 'No' button was clicked
if 'no_count' not in st.session_state:
    st.session_state.no_count = 0
if 'accepted' not in st.session_state:
    st.session_state.accepted = False

# 3. Custom CSS for the Growing "Yes" Button
# The font size increases by 15px for every 'No' click
yes_font_size = 16 + (st.session_state.no_count * 15)
st.markdown(f"""
    <style>
    .stButton > button {{
        transition: all 0.3s ease;
    }}
    /* Target the first button (Yes) to make it grow */
    div[data-testid="column"]:nth-of-type(1) button {{
        font-size: {yes_font_size}px !important;
        height: {yes_font_size * 2}px !important;
        background-color: #ff4b4b !important;
        color: white !important;
    }}
    </style>
""", unsafe_allow_html=True)

# 4. App Content
if not st.session_state.accepted:
    st.header("Will you be my Valentine? 🧸")
    
    # You can swap this URL for any GIF you like
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExOHJueHByZzR4bm9pZzR4bm9pZzR4bm9pZzR4bm9pZzR4bm9pZyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9cw/cLS1cfxvGOPVpf9g3y/giphy.gif")

    col1, col2 = st.columns([1, 1])

    with col1:
        if st.button("YES! ❤️", use_container_width=True):
            st.session_state.accepted = True
            st.rerun()

    with col2:
        no_labels = [
            "No", 
            "Are you sure?", 
            "Really sure??", 
            "Think again!", 
            "Last chance!", 
            "Surely not?", 
            "You're breaking my heart :(", 
            "I'm gonna cry...", 
            "Okay, fine... click yes now?"
        ]
        
        # If we haven't run out of messages, show the 'No' button
        if st.session_state.no_count < len(no_labels):
            if st.button(no_labels[st.session_state.no_count], use_container_width=True):
                st.session_state.no_count += 1
                st.rerun()
        else:
            # If they click 'No' too many times, just show a second 'Yes'
            if st.button("Yes (Final Answer) ❤️", use_container_width=True):
                st.session_state.accepted = True
                st.rerun()

else:
    # 5. Success Screen
    st.balloons()
    st.header("Yay! I knew you'd say yes! 🥰")
    st.image("https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExbmZpZzR4bm9pZzR4bm9pZzR4bm9pZzR4bm9pZzR4bm9pZyZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9cw/MDJ9IbxxvDUQM/giphy.gif")
    st.write("Can't wait for February 14th!")