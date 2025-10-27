import streamlit as st
import random, time
from streamlit_extras.stylable_container import stylable_container
from streamlit_extras.let_it_rain import rain

# ===================== DATA HEWAN =====================
animals = {
    "Gajah": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/63/African_elephant_warning_raised_trunk.jpg/250px-African_elephant_warning_raised_trunk.jpg",
    "Harimau": "https://upload.wikimedia.org/wikipedia/commons/5/56/Tiger.50.jpg",
    "Serigala": "https://upload.wikimedia.org/wikipedia/commons/thumb/6/68/Eurasian_wolf_2.jpg/250px-Eurasian_wolf_2.jpg",
    "Jerapah": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/c6/Rothschild%27s_giraffe_%28Giraffa_camelopardalis_rothschildi%29_-_Murchison_Falls_National_Park.jpg/1200px-Rothschild%27s_giraffe_%28Giraffa_camelopardalis_rothschildi%29_-_Murchison_Falls_National_Park.jpg",
    "Singa": "https://upload.wikimedia.org/wikipedia/commons/7/73/Lion_waiting_in_Namibia.jpg",
    "Panda": "https://upload.wikimedia.org/wikipedia/commons/0/0f/Grosser_Panda.JPG",
    "Zebra": "https://cdn.mos.cms.futurecdn.net/HjFE8NKWuCmgfHCcndJ3rK-1200-80.jpg",
    "Kucing": "https://upload.wikimedia.org/wikipedia/commons/1/15/Cat_August_2010-4.jpg",
    "Anjing": "https://upload.wikimedia.org/wikipedia/commons/c/c0/Golden_Retriever_with_tennis_ball.jpg",
    "Burung Hantu": "https://upload.wikimedia.org/wikipedia/commons/1/17/Barn_Owl%2C_Lancashire.jpg",
    "Kelinci": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQjBI7bN3erUEzfzrbPX78_Vr1WIZ5HiHuJeA&s",
    "Rubah": "https://upload.wikimedia.org/wikipedia/commons/3/30/Vulpes_vulpes_ssp_fulvus.jpg",
    "Hamster": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQeBpPn4huz-wK6oS1-HOE3JkoLEBI5jRYKSg&s",
    "Ular Piton": "https://upload.wikimedia.org/wikipedia/commons/thumb/b/bd/Python_molurus_bivittatus_%281%29.jpg/1200px-Python_molurus_bivittatus_%281%29.jpg",
    "Elang": "https://upload.wikimedia.org/wikipedia/commons/d/db/Bald_eagle_about_to_fly_in_Alaska_%282016%29.jpg"
}

# ===================== KONFIGURASI =====================
st.set_page_config(page_title="Game Tebak Hewan", page_icon="🐾", layout="centered")

# --- Inisialisasi Session State ---
if "is_playing" not in st.session_state:
    st.session_state.is_playing = False
if "score" not in st.session_state:
    st.session_state.score = 0
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "correct_animal" not in st.session_state:
    st.session_state.correct_animal = None
if "highscore" not in st.session_state:
    st.session_state.highscore = 0

# ===================== FUNGSI =====================

def show_image(url):
    try:
        st.image(url, width=400)  # ubah dari use_container_width=True jadi width=400
    except Exception as e:
        st.warning("⚠️ Gambar tidak dapat dimuat. Menampilkan gambar cadangan.")
        print("Error loading image:", e)

        # fallback (gambar cadangan)
        fallback_url = "https://upload.wikimedia.org/wikipedia/commons/a/ac/No_image_available.svg"
        st.image(fallback_url, width=300)

st.markdown("""
<style>
img {
    display: block;
    margin-left: auto;
    margin-right: auto;
}
</style>
""", unsafe_allow_html=True)

def to_menu():
    st.session_state.is_playing = False
    st.rerun()

def start_game():
    st.session_state.is_playing = True
    st.session_state.score = 0
    st.session_state.start_time = time.time()
    st.session_state.correct_animal = random.choice(list(animals.keys()))
    st.rerun()

# ===================== TEMA STYLING =====================
st.markdown("""
<style>
body {
    background: linear-gradient(180deg, #b3f0ff, #e6ffe6);
    font-family: "Poppins", sans-serif;
}
button[data-baseweb="button"] {
    border-radius: 10px !important;
    transition: all 0.3s ease-in-out;
}
button[data-baseweb="button"]:hover {
    transform: scale(1.05);
    background-color: #0b8457 !important;
    color: white !important;
}
div.stButton > button {
    background-color: #3CB371;
    color: white;
    font-weight: bold;
    border: none;
    padding: 10px 20px;
}
h1, h2, h3, h4 {
    color: #004d66;
}
.fade-in {
    animation: fadeIn 0.3s ease-in;
}
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}
</style>
""", unsafe_allow_html=True)

# ===================== HALAMAN MENU =====================
def main_menu():
    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.title("🐾 Game Tebak Hewan 🐾")
    st.image("https://upload.wikimedia.org/wikipedia/commons/7/73/Lion_waiting_in_Namibia.jpg", width=400)
    st.markdown("### 🌿 Tebak nama hewan berdasarkan gambar dalam waktu 120 detik!")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🎮 Mulai Permainan"):
            start_game()
    with col2:
        if st.button("🏆 Lihat Highscore"):
            st.info(f"Highscore Tertinggi Saat Ini: **{st.session_state.highscore} poin**")
    st.markdown("</div>", unsafe_allow_html=True)

# ===================== HALAMAN GAME =====================
def game_page():
    elapsed = int(time.time() - st.session_state.start_time)
    remaining = 120 - elapsed

    if remaining <= 0:
        st.session_state.is_playing = False
        st.warning("⏰ Waktu Habis! Game Over.")
        if st.session_state.score > st.session_state.highscore:
            st.session_state.highscore = st.session_state.score
            st.success("🎉 Selamat! Kamu memecahkan rekor baru!")
        if st.button("🔁 Kembali ke Menu Utama"):
            to_menu()
        return

    st.markdown('<div class="fade-in">', unsafe_allow_html=True)
    st.header(f"⏱️ Waktu tersisa: {remaining} detik")
    st.subheader(f"Skor: {st.session_state.score}")

    correct = st.session_state.correct_animal
    show_image(animals[correct])

    st.write("### Pilih nama hewan yang benar:")
    choices = random.sample(list(animals.keys()), k=4)
    if correct not in choices:
        choices[random.randint(0, 2)] = correct

    col1, col2 = st.columns(2, gap="small")
    for i, c in enumerate(choices):
        col = col1 if i < 2 else col2
        with col:
            if st.button(c, key=f"choice_{c}"):
                if c == correct:
                    st.session_state.score += 1
                    st.session_state.correct_animal = random.choice(list(animals.keys()))
                    st.rerun()
                else:
                    st.session_state.is_playing = False
                    st.error("❌ Salah! Game Over.")
                    if st.session_state.score > st.session_state.highscore:
                        st.session_state.highscore = st.session_state.score
                        st.success("🎉 Selamat! Kamu memecahkan rekor baru!")
                    st.button("🔁 Kembali ke Menu Utama", on_click=to_menu)
                    return
    st.markdown("</div>", unsafe_allow_html=True)

# ===================== MAIN =====================
if not st.session_state.is_playing:
    main_menu()
else:
    game_page()
