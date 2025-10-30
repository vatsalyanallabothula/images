import streamlit as st

st.set_page_config(layout="wide")
st.title("Wallpaper Gallery")

# --- Create 3 equal columns ---
col1, col2, col3 = st.columns(3)

# --- Info1 ---
with col1:
    with st.expander("Info1", expanded=False):  # Start closed
        col1_1, col1_2 = st.columns(2)
        with col1_1:
            st.image("https://wallpaperaccess.com/full/1239388.jpg", use_container_width=True)
            st.caption("Sunrise")
        with col1_2:
            st.image("https://wallpapers.com/images/hd/2560x1440-fall-sunrise-on-landscape-0471974z9mnguo68.jpg", use_container_width=True)
            st.caption("Sunrise Landscape")

# --- Info2 ---
with col2:
    with st.expander("Info2", expanded=False):  # Start closed
        col2_1, col2_2 = st.columns(2)
        with col2_1:
            st.image("https://images.wallpaperscraft.com/image/single/tulips_flowers_field_1369025_2560x1440.jpg", use_container_width=True)
            st.caption("Tulip Field")
        with col2_2:
            st.image("https://wallpapershome.com/images/pages/pic_h/10299.jpg", use_container_width=True)
            st.caption("Colorful Flower Field")

# --- Info3 ---
with col3:
    with st.expander("Info3", expanded=False):  # Start closed
        col3_1, col3_2 = st.columns(2)
        with col3_1:
            st.image("https://images.wallpaperscraft.com/image/single/starry_sky_mountains_stars_119711_2560x1440.jpg", use_container_width=True)
            st.caption("Starry Sky Over Mountains")
        with col3_2:
            st.image("https://cdn.bhdw.net/im/the-nighttime-beauty-of-clouds-and-moonlight-reflected-in-the-clear-93223_w635.webp", use_container_width=True)
            st.caption("Moonlight Reflections")
