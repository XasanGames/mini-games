import streamlit as st
import random

# --- НАСТРОЙКА СТРАНИЦЫ ---
st.set_page_config(page_title="Game Party", layout="centered")

st.markdown("<h3 style='text-align: center; color: grey;'>⬅️ Выбери игру в боковом меню</h3>", unsafe_allow_html=True)
st.title("🎲 Game Party Menu")

# --- СТИЛИ (CSS) ---
st.markdown("""
    <style>
    /* Стиль для кнопки Сброса */
    div.stButton > button:first-child:contains("Сбросить") {
        background: linear-gradient(45deg, #FF0000, #FF4500) !important;
        color: white !important;
        border: none !important;
        width: 100% !important;
        border-radius: 12px !important;
        font-weight: bold !important;
    }
    /* Стиль для кнопки Раздачи/Начала */
    div.stButton > button:first-child:contains("Раздать"), 
    div.stButton > button:first-child:contains("Начать") {
        background: linear-gradient(45deg, #4CAF50, #2E7D32) !important;
        color: white !important;
        width: 100% !important;
        border-radius: 12px !important;
    }
    </style>
    """, unsafe_allow_html=True)

# --- МЕНЮ ВЫБОРА ИГРЫ ---
games = ["Mafia", "Spy (Шпион)"]
selected_game = st.sidebar.selectbox("Выберите игру:", games)

# --- 1. ЛОГИКА МАФИИ ---
if selected_game == "Mafia":
    st.subheader("🕵️‍♂️ Мафия: Настройка ролей")
    
    col1, col2 = st.columns(2)
    with col1:
        player_count = st.number_input("Всего игроков:", min_value=3, max_value=99, value=6)
        mafia_count = st.number_input("Количество мафий:", min_value=1, max_value=player_count, value=1)
    
    with col2:
        # Настройка Доктора
        use_doctor = st.checkbox("Добавить Доктора ➕", value=True)
        doctor_n = st.number_input("Сколько докторов?", 1, 10, 1) if use_doctor else 0
        
        # Настройка Шерифа
        use_sheriff = st.checkbox("Добавить Шерифа 🕵️‍♂️", value=True)
        sheriff_n = st.number_input("Сколько шерифов?", 1, 10, 1) if use_sheriff else 0

    if st.button("🔀 Раздать роли"):
        roles = []
        roles.extend(["Мафия 🔫"] * mafia_count)
        roles.extend(["Доктор ➕"] * doctor_n)
        roles.extend(["Шериф 🕵️‍♂️"] * sheriff_n)
        
        if len(roles) > player_count:
            st.error(f"Ошибка: Спецролей ({len(roles)}) больше, чем игроков ({player_count})!")
        else:
            citizens_count = player_count - len(roles)
            roles.extend(["Житель 👱‍♂️"] * citizens_count)
            random.shuffle(roles)
            
            # Сохранение в состояние сессии
            st.session_state.mafia_roles = roles
            st.session_state.mafia_curr = 0
            st.session_state.mafia_total = player_count
            st.rerun()

    # Отображение ролей Мафии
    if "mafia_roles" in st.session_state:
        m_curr = st.session_state.mafia_curr
        m_total = st.session_state.mafia_total
        
        if m_curr < m_total:
            st.divider()
            st.info(f"Игрок **{m_curr + 1}** из **{m_total}**, узнай свою роль")
            with st.expander("👀 НАЖМИ, ЧТОБЫ УЗНАТЬ РОЛЬ"):
                st.markdown(f"<h1 style='text-align: center; color: #4CAF50;'>{st.session_state.mafia_roles[m_curr]}</h1>", unsafe_allow_html=True)
            
            if st.button("Следующий игрок ➡️"):
                st.session_state.mafia_curr += 1
                st.rerun()
        else:
            st.success("✅ Все роли распределены! Город засыпает...")

# --- 2. ЛОГИКА ШПИОНА ---
elif selected_game == "Spy (Шпион)":
    st.subheader("🕵️‍♀️ Шпион: Кто здесь лишний?")
    
    all_words = [
        "Пицца 🍕", "Бургер 🍔", "Суши 🍣", "Пингвин 🐧", "Жираф 🦒", 
        "Пылесос 🧹", "Гитара 🎸", "Космонавт 🚀", "Пират 🏴‍☠️", "Замок 🏰",
        "Шахматы ♟️", "Вулкан 🌋", "Динозавр 🦖", "Библиотека 📚", "Йога 🧘",
        "Цирк 🎪", "Тюрьма ⛓️", "Подводная лодка 🛥️", "Школа 🏫", "Больница 🏥"
    ]

    spy_player_count = st.number_input("Количество игроков", min_value=3, max_value=30, value=5)
    
    if st.button("🎲 Начать игру"):
        selected_word = random.choice(all_words)
        spy_roles = [selected_word] * int(spy_player_count)
        
        # Назначаем одного случайного шпиона
        spy_index = random.randint(0, spy_player_count - 1)
        spy_roles[spy_index] = "ТЫ ШПИОН 🕵️‍♀️"
        
        st.session_state.spy_roles = spy_roles
        st.session_state.spy_current = 0
        st.session_state.spy_total = spy_player_count
        st.rerun()

    # Отображение ролей Шпиона
    if "spy_roles" in st.session_state:
        s_curr = st.session_state.spy_current
        s_total = st.session_state.spy_total
        
        if s_curr < s_total:
            st.divider()
            st.info(f"Игрок **{s_curr + 1}**, твоя очередь!")
            with st.expander("🔍 ПОСМОТРЕТЬ СЛОВО"):
                st.markdown(f"<h2 style='text-align: center; color: #2196F3;'>{st.session_state.spy_roles[s_curr]}</h2>", unsafe_allow_html=True)
            
            if st.button("Следующий игрок ➡️ "):
                st.session_state.spy_current += 1
                st.rerun()
        else:
            st.success("✅ Все посмотрели слово! Начинайте обсуждение.")

# --- ОБЩАЯ КНОПКА СБРОСА ---
st.divider()
if st.button("🗑️ Сбросить игру (Reset)"):
    # Очистка всех данных игрового процесса
    keys_to_clear = ["mafia_roles", "mafia_curr", "mafia_total", "spy_roles", "spy_current", "spy_total"]
    for key in keys_to_clear:
        if key in st.session_state:
            del st.session_state[key]
    st.rerun()