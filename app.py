import streamlit as st
import base64
import os

# --- PAGE CONFIG ---
st.set_page_config(page_title="Hasechittara Arts", layout="wide", page_icon="🎨")

# --- LOAD CUSTOM CSS ---
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# --- SET BACKGROUND GRADIENT ---
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 50%, #fecfef 100%);
        color: white;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --- NAVIGATION BAR ---
st.markdown("""
<div class="navbar">
  <div class="nav-left">HASECHITTARA ARTS</div>
  <div class="nav-right">
     <a href="#contact">Contact</a>  
     <a href="#contact">Home</a>
     <a href="#gallery">Gallery</a>
     <a href="#events">Events</a>
     <a href="#shop">Shop / Buy Arts</a>
     <a href="#achievements">Achievements</a>
     <a href="#work">Workshops / Training</a>        
     <a href="#work">Support Us / Join Us</a>       
     <a href="#about">About / Our Heritage</a>
  </div>
</div>
""", unsafe_allow_html=True)

# --- HERO SECTION ---
st.markdown("""
<div class="hero-section">
  <div class="overlay">
    <p class="subtitle">Art by</p>
    <h1 class="main-title">HASECHITTARA ARTS</h1>
  </div>
</div>
""", unsafe_allow_html=True)

# --- GALLERY SECTION ---
st.markdown("<div id='gallery'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Gallery</h2>", unsafe_allow_html=True)

# Display all images from the images folder
image_files = [f for f in os.listdir("images") if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
cols = st.columns(3)
for i, img in enumerate(image_files):
    path = os.path.join("images", img)
    with cols[i % 3]:
        st.image(path, use_container_width=True, caption=img.replace('.jpg', '').replace('_', ' ').title())

# --- EVENTS SECTION ---
st.markdown("<div id='events'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Events</h2>", unsafe_allow_html=True)

# Event 1
st.markdown("""
<div class="content-box">
  <h3>ಹಸೆ ಚಿತ್ತಾರ ತರಬೇತಿ ಶಿಬಿರ</h3>
  <p>ಹಸೆ ಚಿತ್ತಾರ ಪುನರ್ಜೀವನಕ್ಕಾಗಿ ಶಾಲಾ ಮಕ್ಕಳಿಗೆ ಹಸೆ ಚಿತ್ತಾರ ತರಬೇತಿ ಶಿಬಿರ</p>
</div>
""", unsafe_allow_html=True)

# Display school images
event1_cols = st.columns(2)
school_images = ["arts1.jpg", "arts2.jpg"]
for i, img in enumerate(school_images):
    path = os.path.join("images", img)
    if os.path.exists(path):
        with event1_cols[i]:
            st.image(path, use_container_width=True, caption=f"School Event {i+1}")

# Event 2
st.markdown("""
<div class="content-box">
  <h3>ಬೆಂಗಳೂರು ಹಬ್ಬದಲ್ಲಿ ಹಸೆ ಚಿತ್ತಾರ ಪ್ರದರ್ಶನ</h3>
  <p>ಕರ್ನಾಟಕ ರಾಜ್ಯ ಸರ್ಕಾರ ಆಯೋಜಿಸಿದ ಬೆಂಗಳೂರು ಹಬ್ಬದಲ್ಲಿ ಹಸೆ ಚಿತ್ತಾರ ವಿಶೇಷ ಪ್ರದರ್ಶನ ಮತ್ತು ಮಾರಾಟಕ್ಕೆ ಅವಕಾಶ ನೀಡಲಾಗಿತ್ತು. ಪ್ರೇಕ್ಷಕರಿಂದ ವಿಶೇಷ ಮೆಚ್ಚಿಗೆ ಮತ್ತು ಮಾರಾಟ ನಡೆಯಿತ್ತು.</p>
</div>
""", unsafe_allow_html=True)

# Display event 2 images
event2_cols = st.columns(2)
event2_images = ["cultural2.jpg", "banner.jpg"]
for i, img in enumerate(event2_images):
    path = os.path.join("images", img)
    if os.path.exists(path):
        with event2_cols[i]:
            st.image(path, use_container_width=True, caption=f"Bangalore Event {i+1}")

# Event 3
st.markdown("""
<div class="content-box">
  <h3>ಬೆಂಗಳೂರಿನ ಕನಕಪುರದಲ್ಲಿ ಹಸೆ ಚಿತ್ತಾರ ತರಬೇತಿ ಶಿಬಿರ</h3>
  <p>ಬೆಂಗಳೂರಿನ ಕನಕಪುರದ "ಪ್ರಯೋಗ" ಸಂಸ್ಥೆಯ ಆವರಣದಲ್ಲಿ 40 ಕ್ಕೂ ಅಧಿಕ ಮಕ್ಕಳಿಗೆ ಮತ್ತು ಪೋಷಕರಿಗೆ ಹಸೆ ಚಿತ್ತಾರ ತರಬೇತಿ ಶಿಬಿರ ಏರ್ಪಡಿಸಲಾಗಿತ್ತು. ಎಲ್ಲರೂ ತುಂಬಾ ಆಸಕ್ತಿಯಿಂದ ಭಾಗವಹಿಸಿ ಬುಟ್ಟಿ ಚಿತ್ತಾರ, ಹಸೆ ಚಿತ್ತಾರ, ಗೋಡೆ ಚಿತ್ತಾರ ಅಭ್ಯಾಸ ಮಾಡಿ ಪ್ರದರ್ಶಿಸಿದರು. ಚಿತ್ರಕಲಾವಿಧರಾದ ಕೃಷ್ಣಮೂರ್ತಿ ಮತ್ತು ರೂಪ ದಂಪತಿಗಳು ಹಾಗೂ ಅವರ ಸ್ನೇಹಿತರ ಸಂಘಟನೆ ಈ ಶಿಬಿರವನ್ನು ಆಯೋಜಿಸಿತ್ತು.</p>
  <br>
  <p>ಹಸೆ ಚಿತ್ತಾರ ಕರ್ನಾಟಕದ ಮಲೆನಾಡಿನಲ್ಲಿ ಈಗಲೂ ಕಂಡುಬರುವ ನೆಲಮೂಲದ ಆಚರಣೆ ಮೂಲದ ಚಿತ್ರಕಲೆಗಳಲಿ ವಿಶಿಷ್ಟ ಸ್ವರೂಪದ್ದಾಗಿದ್ದು ತನ್ನದೇ ಆದ ಸಂಪ್ರದಾಯಿಕ ಅಂತಸತ್ವ ಹೊಂದಿದೆ. ಜಾಮಿತಿಯ ಅಂಶಗಳು, ಆದಿಮ ರೇಖಾ ವಿನ್ಯಾಸದ ಹಸೆ ಚಿತ್ತಾರ ಮಕ್ಕಳ ಸೃಜನಶೀಲತೆ, ಕಲ್ಪನಾಶೀಲತೆ ಮತ್ತು ಏಕಾಗ್ರತೆ ಹೆಚ್ಚಿಸುವಲ್ಲಿಯೂ ಸಹ ಸಹಕಾರಿಯಾಗಲಿದೆ ಎಂದು ಹಸೆ ಚಿತ್ತಾರ ಕಲಾವಿದ, ಸಂಶೋಧಕರಾದ ರವಿರಾಜ್ ಸಾಗರ್ ನುಡಿದರು. ಕಲಾವಿದೆ ಉಷಾ ಹಸೆ ಚಿತ್ತಾರ ಸ್ವರೂಪ, ವಿನ್ಯಾಸ ಕುರಿತು ವಿವರಿಸಿ ಮೂರು ದಿನಗಳ ಕಾಲ ತರಭೇತಿ ನೀಡಿದರು. ಮಕ್ಕಳೊಂದಿಗೆ ಮಕ್ಕಳ ಪಾಲಕರು ಸಹ ಚಿತ್ತಾರ ತರಬೇತಿಯಲ್ಲಿ ಭಾಗವಹಿಸಿದ್ದು ವಿಶೇಷವಾಗಿತ್ತು.</p>
</div>
""", unsafe_allow_html=True)

# Display event 3 images
event3_cols = st.columns(2)
event3_images = ["team.jpg", "work1.jpg"]
for i, img in enumerate(event3_images):
    path = os.path.join("images", img)
    if os.path.exists(path):
        with event3_cols[i]:
            st.image(path, use_container_width=True, caption=f"Kanakapura Event {i+1}")

# Event 4
st.markdown("""
<div class="content-box">
  <h3>ಜಿ ಟ್ವೆಂಟಿ ಶೃಂಗಸಭೆಯಲ್ಲಿ ಹಸೆ ಚಿತ್ತಾರ ಪ್ರದರ್ಶನ</h3>
  <p>ಭಾರತ ಅಧ್ಯಕ್ಷತೆಯ ಜಿ20 ಶೃಂಗ ಸಭೆಯಲ್ಲಿ ಹಸೆ ಚಿತ್ತಾರ ಪ್ರದರ್ಶನದಲ್ಲಿ ಭಾಗವಹಿಸಿದ ಕ್ಷಣಗಳು.</p>
  <p><strong>ರವಿರಾಜ್ ಸಾಗರ್</strong></p>
</div>
""", unsafe_allow_html=True)

# Display event 4 images (placeholder for now)
event4_cols = st.columns(2)
event4_images = ["work2.jpg", "banner.jpg"]  # You can replace these later
for i, img in enumerate(event4_images):
    path = os.path.join("images", img)
    if os.path.exists(path):
        with event4_cols[i]:
            st.image(path, use_container_width=True, caption=f"G20 Event {i+1}")



# --- SHOP SECTION ---
st.markdown("<div id='shop'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Shop / Buy Arts</h2>", unsafe_allow_html=True)

st.markdown("""
<div class="content-box">
  <h3>ಮನೆ ಬಾಗಿಲಿಗೆ ಹಸೆ ಚಿತ್ತಾರ</h3>
  <p>ಮನೆ ಬಾಗಿಲಿಗೆ ಹಸೆ ಚಿತ್ತಾರ. ಮದುವೆ ಶಾಸ್ತ್ರಗಳಿಗೆ, ಮನೆಯ ಅಲಂಕಾರಕ್ಕೆ ಕೊಂಡು ಪ್ರೋತ್ಸಾಹಿಸಿ</p>
</div>
""", unsafe_allow_html=True)

st.image("images/work1.jpg", use_container_width=True, caption="ಮನೆ ಬಾಗಿಲಿಗೆ ಹಸೆ ಚಿತ್ತಾರ")

# --- ACHIEVEMENTS SECTION ---
st.markdown("<div id='achievements'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Achievements</h2>", unsafe_allow_html=True)

st.markdown("""
<div class="content-box">
  <h3>ರಾಷ್ಟ್ರಮಟ್ಟದ ಸಂಪ್ರದಾಯಿಕ ಚಿತ್ತಾರ ಸ್ಪರ್ಧೆ</h3>
  <p>ಕರ್ನಾಟಕ ಹಸೆ ಚಿತ್ತಾರ ಪರಿಷತ್ತು ಆಯೋಜಿಸಿದ್ದ ರಾಷ್ಟ್ರಮಟ್ಟದ ಸಾಂಪ್ರದಾಯಿಕ ಚಿತ್ರಕಲಾಸ್ಪರ್ಧೆಯ ಫಲಿತಾಂಶ ಘೋಷಣೆ ಮಾಡಲಾಗಿದೆ. ಪರಿಷತ್ತಿನ ಮುಂದಿನ ಕಾರ್ಯಕ್ರಮಗಳಲ್ಲಿ ವಿಜೇತರನ್ನು ಗೌರವಿಸಿ ಬಹುಮಾನ ನೀಡಲಾಗುವುದು.</p>
</div>
""", unsafe_allow_html=True)

st.image("images/arts1.jpg", use_container_width=True, caption="National Traditional Art Competition")

st.markdown("""
<div class="content-box">
  <h3>ಹಸೆ ಚಿತ್ತಾರ ಪರಿಷತ್ತಿನ ಸದಸ್ಯತ್ವ ಅಭಿಯಾನ</h3>
  <p>ಕರ್ನಾಟಕ ಹಸೆ ಚಿತ್ತಾರ ಪರಿಷತ್ ರಾಜ್ಯ ಸಮಿತಿಗೆ ಸದಸ್ಯತ್ವ ಅಭಿಯಾನ ಆರಂಭಿಸಲಾಗಿದೆ. ಆಸಕ್ತರು ಸಂಪರ್ಕಿಸಿ.</p>
</div>
""", unsafe_allow_html=True)

st.image("images/team.jpg", use_container_width=True, caption="Membership Campaign")

# --- SHOP SECTION ---
st.markdown("<div id='shop'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Shop / Buy Arts</h2>", unsafe_allow_html=True)

st.markdown("""
<div class="content-box">
  <h3>ಮನೆ ಬಾಗಿಲಿಗೆ ಹಸೆ ಚಿತ್ತಾರ</h3>
  <p>ಮನೆ ಬಾಗಿಲಿಗೆ ಹಸೆ ಚಿತ್ತಾರ. ಮದುವೆ ಶಾಸ್ತ್ರಗಳಿಗೆ, ಮನೆಯ ಅಲಂಕಾರಕ್ಕೆ ಕೊಂಡು ಪ್ರೋತ್ಸಾಹಿಸಿ.</p>
</div>
""", unsafe_allow_html=True)

st.image("images/work1.jpg", use_container_width=True, caption="ಮನೆ ಬಾಗಿಲಿಗೆ ಹಸೆ ಚಿತ್ತಾರ")

# --- ACHIEVEMENTS SECTION ---
st.markdown("<div id='achievements'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Achievements</h2>", unsafe_allow_html=True)

st.markdown("""
<div class="content-box">
  <h3>ರಾಷ್ಟ್ರಮಟ್ಟದ ಸಂಪ್ರದಾಯಿಕ ಚಿತ್ತಾರ ಸ್ಪರ್ಧೆ</h3>
  <p>ಕರ್ನಾಟಕ ಹಸೆ ಚಿತ್ತಾರ ಪರಿಷತ್ತು ಆಯೋಜಿಸಿದ್ದ ರಾಷ್ಟ್ರಮಟ್ಟದ ಸಾಂಪ್ರದಾಯಿಕ ಚಿತ್ರಕಲಾಸ್ಪರ್ಧೆಯ ಫಲಿತಾಂಶ ಘೋಷಣೆ ಮಾಡಲಾಗಿದೆ. ಪರಿಷತ್ತಿನ ಮುಂದಿನ ಕಾರ್ಯಕ್ರಮಗಳಲ್ಲಿ ವಿಜೇತರನ್ನು ಗೌರವಿಸಿ ಬಹುಮಾನ ನೀಡಲಾಗುವುದು.</p>
</div>
""", unsafe_allow_html=True)

st.image("images/arts1.jpg", use_container_width=True, caption="National Traditional Art Competition")

st.markdown("""
<div class="content-box">
  <h3>ಹಸೆ ಚಿತ್ತಾರ ಪರಿಷತ್ತಿನ ಸದಸ್ಯತ್ವ ಅಭಿಯಾನ</h3>
  <p>ಕರ್ನಾಟಕ ಹಸೆ ಚಿತ್ತಾರ ಪರಿಷತ್ ರಾಜ್ಯ ಸಮಿತಿಗೆ ಸದಸ್ಯತ್ವ ಅಭಿಯಾನ ಆರಂಭಿಸಲಾಗಿದೆ. ಆಸಕ್ತರು ಸಂಪರ್ಕಿಸಿ.</p>
</div>
""", unsafe_allow_html=True)

st.image("images/team.jpg", use_container_width=True, caption="Membership Campaign")

# --- SHOP SECTION ---
st.markdown("<div id='shop'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Shop / Buy Arts</h2>", unsafe_allow_html=True)

st.markdown("""
<div class="content-box">
  <h3>ಮನೆ ಬಾಗಿಲಿಗೆ ಹಸೆ ಚಿತ್ತಾರ</h3>
  <p>ಮನೆ ಬಾಗಿಲಿಗೆ ಹಸೆ ಚಿತ್ತಾರ. ಮದುವೆ ಶಾಸ್ತ್ರಗಳಿಗೆ, ಮನೆಯ ಅಲಂಕಾರಕ್ಕೆ ಕೊಂಡು ಪ್ರೋತ್ಸಾಹಿಸಿ.</p>
</div>
""", unsafe_allow_html=True)

st.image("images/work1.jpg", use_container_width=True, caption="ಮನೆ ಬಾಗಿಲಿಗೆ ಹಸೆ ಚಿತ್ತಾರ")

# --- ACHIEVEMENTS SECTION ---
st.markdown("<div id='achievements'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Achievements</h2>", unsafe_allow_html=True)

st.markdown("""
<div class="content-box">
  <h3>ರಾಷ್ಟ್ರಮಟ್ಟದ ಸಂಪ್ರದಾಯಿಕ ಚಿತ್ತಾರ ಸ್ಪರ್ಧೆ</h3>
  <p>ಕರ್ನಾಟಕ ಹಸೆ ಚಿತ್ತಾರ ಪರಿಷತ್ತು ಆಯೋಜಿಸಿದ್ದ ರಾಷ್ಟ್ರಮಟ್ಟದ ಸಾಂಪ್ರದಾಯಿಕ ಚಿತ್ರಕಲಾಸ್ಪರ್ಧೆಯ ಫಲಿತಾಂಶ ಘೋಷಣೆ ಮಾಡಲಾಗಿದೆ. ಪರಿಷತ್ತಿನ ಮುಂದಿನ ಕಾರ್ಯಕ್ರಮಗಳಲ್ಲಿ ವಿಜೇತರನ್ನು ಗೌರವಿಸಿ ಬಹುಮಾನ ನೀಡಲಾಗುವುದು.</p>
</div>
""", unsafe_allow_html=True)

st.image("images/arts1.jpg", use_container_width=True, caption="National Traditional Art Competition")

st.markdown("""
<div class="content-box">
  <h3>ಹಸೆ ಚಿತ್ತಾರ ಪರಿಷತ್ತಿನ ಸದಸ್ಯತ್ವ ಅಭಿಯಾನ</h3>
  <p>ಕರ್ನಾಟಕ ಹಸೆ ಚಿತ್ತಾರ ಪರಿಷತ್ ರಾಜ್ಯ ಸಮಿತಿಗೆ ಸದಸ್ಯತ್ವ ಅಭಿಯಾನ ಆರಂಭಿಸಲಾಗಿದೆ. ಆಸಕ್ತರು ಸಂಪರ್ಕಿಸಿ.</p>
</div>
""", unsafe_allow_html=True)

st.image("images/team.jpg", use_container_width=True, caption="Membership Campaign")

# --- WORK SECTION ---
st.markdown("<div id='work'></div>", unsafe_allow_html=True)
st.markdown("<h2 class='section-title'>Selected Work</h2>", unsafe_allow_html=True)

cols = st.columns(3)
for i, img in enumerate(["work1.jpg", "work2.jpg", "arts1.jpg"]):
    path = os.path.join("images", img)
    if os.path.exists(path):
        with cols[i % 3]:
            st.image(path, use_container_width=True, caption=f"Artwork {i+1}")

# --- ABOUT SECTION ---
st.markdown("<div id='about'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="content-box">
  <h2>About</h2>
  <p>
  Hasechittara Arts celebrates <b>Deevara Samskruti</b> — the traditional coastal 
  art of Karnataka. Our mission is to bring these timeless art forms to the modern 
  world through storytelling, exhibitions, and creative collaborations.
  </p>
</div>
""", unsafe_allow_html=True)

# --- CONTACT SECTION ---
st.markdown("<div id='contact'></div>", unsafe_allow_html=True)
st.markdown("""
<div class="content-box">
  <h2>Contact</h2>
  <p>📧 contact@hasechittaraarts.in</p>
  <p>📍 Coastal Karnataka, India</p>
</div>
""", unsafe_allow_html=True)

# --- FOOTER ---
st.markdown("""
<footer class="footer">
  © 2025 Hasechittara Arts | Designed with ❤️ by Rashmitha KL
</footer>
""", unsafe_allow_html=True)
