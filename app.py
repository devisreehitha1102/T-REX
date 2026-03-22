import streamlit as st
import streamlit.components.v1 as components
import os

st.set_page_config(page_title="T-Rex Runner", page_icon="🦖", layout="wide")

st.title("🦖 T-Rex Runner Streamlit App")
st.markdown("Play the classic T-Rex game directly inside Streamlit! The score syncs when the game ends.")

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### Game")
    st.info("💡 **Tip:** Click inside the game area once to focus, then press **Space** or **Up Arrow** to jump.")
    # Declare the component utilizing the current directory which contains index.html
    game_path = os.path.dirname(os.path.abspath(__file__))
    trex_game = components.declare_component("trex_game", path=game_path)
    
    # Render the game component with an explicit height and a default value
    component_value = trex_game(height=350, default={"score": 0, "isGameOver": False})

with col2:
    st.markdown("### Stats 📊")
    
    # Use fallback if component_value is somehow None
    current_score = component_value.get("score", 0) if isinstance(component_value, dict) else 0
    is_game_over = component_value.get("isGameOver", False) if isinstance(component_value, dict) else False
    
    st.metric(label="Latest Score", value=current_score)
    
    if is_game_over and current_score > 0:
        st.error(f"Game Over! You scored {current_score} points. 💥")
        # Ensure we only show balloons once by checking if we already showed it for this score
        if f'balloon_shown_{current_score}' not in st.session_state:
            st.balloons()
            st.session_state[f'balloon_shown_{current_score}'] = True
    else:
        st.success("You are playing! 🏃‍♂️")

st.write("---")
st.markdown("Developed with ❤️ using Python, Streamlit, and p5.js!")
