# import streamlit as st
# import random

# # Настройка страницы
# st.set_page_config(page_title="Game Party", layout="centered")

# st.title("🎲 Game Party Menu")

# # Список игр
# games = ["Mafia", "Spy (Шпион)"]
# selected_game = st.sidebar.selectbox("Выберите игру:", games)

# # --- ЛОГИКА МАФИИ ---
# if selected_game == "Mafia":
#     st.subheader("🕵️‍♂️ Мафия: Настройка ролей")
    
#     col1, col2 = st.columns(2)
#     with col1:
#         player_count = st.number_input("Всего игроков     >> (3-20) <<", min_value=3, max_value=20, value=6)
#         mafia_count = st.number_input("Количество мафий  >> (1-5) <<", min_value=1, max_value=5, value=1)
#     with col2:
#         doctor_count = st.checkbox("Добавить Доктора ➕", value=True)
#         sheriff_count = st.checkbox("Добавить Шерифа 🕵️‍♂️", value=True)

#     # Кнопка раздачи
#     if st.button("🔀 Раздать роли"):
#         roles = ["Мафия 🔫"] * mafia_count
#         if doctor_count: roles.append("Доктор ➕")
#         if sheriff_count: roles.append("Шериф 🕵️‍♂️")
        
#         if len(roles) > player_count:
#             st.error(f"Слишком много спецролей для {player_count} игроков!")
#         else:
#             citizens_count = player_count - len(roles)
#             roles.extend(["Житель 👱‍♂️"] * citizens_count)
#             random.shuffle(roles)
            
#             # Инициализируем всё сразу
#             st.session_state.roles = roles
#             st.session_state.current_player = 0
#             st.session_state.total_p = player_count
#             st.rerun()

#     # Проверка существования ключей перед использованием
#     if "roles" in st.session_state and "total_p" in st.session_state:
#         curr = st.session_state.current_player
#         total = st.session_state.total_p
        
#         if curr < total:
#             st.divider()
#             st.info(f"Игрок **{curr + 1}** из **{total}**, подойдите к экрану")
            
#             with st.expander("👀 НАЖМИ, ЧТОБЫ УЗНАТЬ РОЛЬ"):
#                 role_now = st.session_state.roles[curr]
#                 st.markdown(f"""
#                 <div style="background-color: #262730; padding: 50px; border-radius: 15px; text-align: center; border: 3px solid #4CAF50;">
#                     <h1 style="color: white; margin: 0; font-size: 40px;">{role_now}</h1>
#                 </div>
#                 """, unsafe_allow_html=True)
                
#             if st.button("Следующий игрок ➡️"):
#                 st.session_state.current_player += 1
#                 st.rerun()
#         else:
#             st.success("✅ Все роли распределены! Город засыпает...")

# # --- ЛОГИКА ШПИОНА ---
# elif selected_game == "Spy (Шпион)":
#     st.subheader("🕵️‍♀️ Шпион: Кто здесь лишний?")
#     st.info("В разработке: здесь будет выбор локации и скрытая роль шпиона.")

# # --- НИЖНЯЯ ЧАСТЬ ---
# st.divider()
# if st.button("🗑️ Сбросить игру (Reset)"):
#     # Очищаем только игровые данные
#     for key in ["roles", "current_player", "total_p"]:
#         if key in st.session_state:
#             del st.session_state[key]
#     st.rerun()

# # Стили (всегда внизу)
# st.markdown("""
#     <style>
#     /* Ищем кнопку, которая содержит текст "Сбросить" */
#     div.stButton > button:has(p:contains("Сбросить")), 
#     div.stButton > button:has(span:contains("Сбросить")) {
#         background: linear-gradient(45deg, #FF0000, #FF4500, #FF8C00) !important;
#         color: white !important;
#         border: none !important;
#         width: 100% !important;
#         height: 3em !important;
#         font-weight: bold !important;
#         font-size: 1.2rem !important;
#         border-radius: 12px !important;
#         box-shadow: 0 4px 15px rgba(255, 69, 0, 0.4) !important;
#         transition: 0.3s !important;
#     }

#     /* Эффект при наведении */
#     div.stButton > button:has(p:contains("Сбросить")):hover {
#         transform: scale(1.02) !important;
#         box-shadow: 0 6px 20px rgba(255, 69, 0, 0.6) !important;
#         opacity: 0.9 !important;
#     }
#     </style>
#     """, unsafe_allow_html=True)

# # --- ЛОГИКА ШПИОНА ---
# if selected_game == "Spy (Шпион)":
#     st.subheader("🕵️‍♀️ Шпион: Кто здесь лишний?")
    
#     # Список слов
#     all_words = [
#     # Еда и Напитки
#     "Пицца 🍕", "Бургер 🍔", "Суши 🍣", "Мороженое 🍦", "Пончик 🍩", 
#     "Пельмени 🥟", "Шоколад 🍫", "Кофе ☕", "Кока-кола 🥤", "Арбуз 🍉", 
#     "Лимон 🍋", "Стейк 🥩", "Яичница 🍳", "Мед 🍯", "Торт 🎂",
    
#     # Животные и Природа
#     "Пингвин 🐧", "Жираф 🦒", "Кенгуру 🦘", "Хамелеон 🦎", "Панда 🐼", 
#     "Акула 🦈", "Слон 🐘", "Летучая мышь 🦇", "Медведь 🐻", "Хомяк 🐹", 
#     "Комар 🦟", "Лев 🦁", "Осьминог 🐙", "Зебра 🦓", "Кактус 🌵",
    
#     # Предметы и Гаджеты
#     "Пылесос 🧹", "Микроволновка ⚡", "Фотоаппарат 📸", "Телескоп 🔭", "Фонарик 🔦", 
#     "Зонтик ☔", "Гитара 🎸", "Утюг 💨", "Наушники 🎧", "Будильник ⏰", 
#     "Зеркало 🪞", "Велосипед 🚲", "Фен 💇", "Скейтборд 🛹", "Компас 🧭",
    
#     # Профессии и Персонажи
#     "Программист 💻", "Пожарный 👨‍🚒", "Космонавт 🚀", "Фокусник 🪄", "Художник 🎨", 
#     "Блогер 🤳", "Балерина 🩰", "Детектив 🕵️‍♂️", "Врач 🩺", "Пират 🏴‍☠️", 
#     "Ниндзя 🥷", "Супермен 🦸‍♂️", "Повар 👨‍🍳", "Рыцарь ⚔️", "Клоун 🤡",
    
#     # Места и Здания
#     "Пирамида 📐", "Небоскреб 🏙️", "Эйфелева башня 🗼", "Маяк 🚨", "Замок 🏰", 
#     "Библиотека 📚", "Тюрьма ⛓️", "Бассейн 🏊", "Стадион 🏟️", "Музей 🖼️",
    
#     # Спорт и Хобби
#     "Футбол ⚽", "Шахматы ♟️", "Бокс 🥊", "Рыбалка 🎣", "Йога 🧘", 
#     "Танцы 💃", "Рисование 🖌️", "Карты 🃏", "Боулинг 🎳", "Теннис 🎾",
    
#     # Разное / Сложное
#     "Динозавр 🦖", "Радуга 🌈", "Бриллиант 💎", "Фейерверк 🎆", "Магнит 🧲", 
#     "Чемодан 🧳", "Карусель 🎠", "Ракета 🚀", "Вулкан 🌋", "Снежинка ❄️",
#     "Глобус 🌍", "Грампластинка  vinyl", "Микроскоп 🔬", "Гроза ⚡", "Статуя 🗿"
# ]

#     spy_player_count = st.number_input("Количество игроков", min_value=3, max_value=20, value=5)
        
#     if st.button("🎲 Начать игру"):
#         selected_loc = random.choice(locations)
#         # Создаем список: все локации, кроме одной
#         spy_roles = [selected_loc] * int(spy_player_count)
#         # Один игрок становится шпионом
#         spy_index = random.randint(0, spy_player_count - 1)
#         spy_roles[spy_index] = "ТЫ ШПИОН 🕵️‍♀️"
        
#         st.session_state.spy_roles = spy_roles
#         st.session_state.spy_current = 0
#         st.session_state.spy_total = spy_player_count
#         st.rerun()

# # Процесс раздачи в Шпионе
# if "spy_roles" in st.session_state:
#     s_curr = st.session_state.spy_current
#     s_total = st.session_state.spy_total
    
#     if s_curr < s_total:
#             st.info(f"Игрок **{s_curr + 1}**, твоя очередь!")
#             with st.expander("СЕКРЕТНОЕ СЛОВО"):
#                 role_text = st.session_state.spy_roles[s_curr]
#                 st.markdown(f"""
#                 <div style="background-color: #262730; padding: 40px; border-radius: 15px; text-align: center; border: 2px solid #2196F3;">
#                     <h2 style="color: white; margin: 0;">{role_text}</h2>
#                 </div>
#                 """, unsafe_allow_html=True)
            
#             if st.button("Следующий игрок ➡️"):
#                 st.session_state.spy_current += 1
#                 st.rerun()
#     else:
#         st.success("Все посмотрели слово! Засекайте время.")

import streamlit as st
import random

# Настройка страницы
st.set_page_config(page_title="Game Party", layout="centered")
st.write("⬆️ Выбери игру! (левый правый угол)")
st.title("🎲 Game Party Menu")

# Список игр
games = ["Mafia", "Spy (Шпион)"]
selected_game = st.sidebar.selectbox("Выберите игру:", games)

# --- ЛОГИКА МАФИИ ---
if selected_game == "Mafia":
    st.subheader("🕵️‍♂️ Мафия: Настройка ролей")
    
    col1, col2 = st.columns(2)
    with col1:
        player_count = st.number_input("Всего игроков (3-20)", min_value=3, max_value=20, value=6)
        mafia_count = st.number_input("Количество мафий (1-5)", min_value=1, max_value=5, value=1)
    with col2:
        doctor_count = st.checkbox("Добавить Доктора ➕", value=True)
        sheriff_count = st.checkbox("Добавить Шерифа 🕵️‍♂️", value=True)

    if st.button("🔀 Раздать роли"):
        roles = ["Мафия 🔫"] * mafia_count
        if doctor_count: roles.append("Доктор ➕")
        if sheriff_count: roles.append("Шериф 🕵️‍♂️")
        
        if len(roles) > player_count:
            st.error(f"Слишком много спецролей!")
        else:
            citizens_count = player_count - len(roles)
            roles.extend(["Житель 👱‍♂️"] * citizens_count)
            random.shuffle(roles)
            
            st.session_state.roles = roles
            st.session_state.current_player = 0
            st.session_state.total_p = player_count
            st.rerun()

    if "roles" in st.session_state and "total_p" in st.session_state:
        curr = st.session_state.current_player
        total = st.session_state.total_p
        
        if curr < total:
            st.divider()
            st.info(f"Игрок **{curr + 1}** из **{total}**, подойдите к экрану")
            with st.expander("👀 НАЖМИ, ЧТОБЫ УЗНАТЬ РОЛЬ"):
                st.markdown(f"<h1 style='text-align: center;'>{st.session_state.roles[curr]}</h1>", unsafe_allow_html=True)
            if st.button("Следующий игрок ➡️"):
                st.session_state.current_player += 1
                st.rerun()
        else:
            st.success("✅ Все роли распределены! Город засыпает...")

# --- ЛОГИКА ШПИОНА ---
elif selected_game == "Spy (Шпион)":
    st.subheader("🕵️‍♀️ Шпион: Кто здесь лишний?")
    
    all_words = [
        "Пицца 🍕", "Бургер 🍔", "Суши 🍣", "Пингвин 🐧", "Жираф 🦒", 
        "Пылесос 🧹", "Гитара 🎸", "Космонавт 🚀", "Пират 🏴‍☠️", "Замок 🏰",
        "Шахматы ♟️", "Вулкан 🌋", "Динозавр 🦖", "Библиотека 📚", "Йога 🧘"
    ]

    spy_player_count = st.number_input("Количество игроков", min_value=3, max_value=20, value=5)
        
    if st.button("🎲 Начать игру"):
        selected_word = random.choice(all_words)
        spy_roles = [selected_word] * int(spy_player_count)
        spy_index = random.randint(0, spy_player_count - 1)
        spy_roles[spy_index] = "ТЫ ШПИОН 🕵️‍♀️"
        
        st.session_state.spy_roles = spy_roles
        st.session_state.spy_current = 0
        st.session_state.spy_total = spy_player_count
        st.rerun()

    if "spy_roles" in st.session_state:
        s_curr = st.session_state.spy_current
        s_total = st.session_state.spy_total
        
        if s_curr < s_total:
            st.info(f"Игрок **{s_curr + 1}**, твоя очередь!")
            with st.expander("СЕКРЕТНОЕ СЛОВО"):
                st.markdown(f"<h2 style='text-align: center; color: #2196F3;'>{st.session_state.spy_roles[s_curr]}</h2>", unsafe_allow_html=True)
            if st.button("Следующий игрок ➡️"):
                st.session_state.spy_current += 1
                st.rerun()
        else:
            st.success("✅ Все посмотрели слово! Засекайте время.")

# --- НИЖНЯЯ ЧАСТЬ ---
st.divider()
if st.button("🗑️ Сбросить игру (Reset)"):
    # Очищаем все игровые данные из сессии
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.rerun()

# Стили для кнопки сброса
st.markdown("""
    <style>
    div.stButton > button:first-child[data-testid="baseButton-secondary"] {
        background: linear-gradient(45deg, #FF0000, #FF4500) !important;
        color: white !important;
        width: 100% !important;
        border-radius: 12px !important;
    }
    </style>
    """, unsafe_allow_html=True)