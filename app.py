from google import genai
import streamlit as st

# Настройка на страницата
st.set_page_config(
    page_title="Учителски AI Асистент", page_icon="🤖", layout="centered"
)

st.title("🤖 AI Асистент за учители")
st.markdown(
    "Този чатбот може да ви помага с подготовката на уроци, създаване на тестове"
    " и обяснение на понятия."
)

# Въвеждане на API ключ от потребителя (или може да се вземе от environment променливи)
api_key = st.text_input(
    "Въведете вашето Google Gemini API Key:", type="password"
)

if api_key:
  # Инициализиране на клиента за Gemini
  client = genai.Client(api_key=api_key)

  # Поддържане на историята на чата в сесията
  if "messages" not in st.session_state:
    st.session_state.messages = []

  # Извеждане на предишните съобщения в чата
  for message in st.session_state.messages:
    with st.chat_message(message["role"]):
      st.markdown(message["content"])

  # Поле за въвеждане на ново съобщение от потребителя
  if prompt := st.chat_input(
      "С какво да ви помогна днес? (напр. 'Направи тест по история с 5 въпроса')"
  ):
    # Добавяне на потребителското съобщение към историята
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
      st.markdown(prompt)

    # Генериране на отговор от Gemini модела
    with st.chat_message("assistant"):
      with st.spinner("Мисля си..."):
        try:
          # Използваме актуалния модел gemini-2.5-flash
          response = client.models.generate_content(
              model="gemini-2.5-flash",
              contents=(
                  "Ти си полезен помощник на учител в училище. Помагай с"
                  f" педагогически съвети и материали. Въпросът е: {prompt}"
              ),
          )
          bot_reply = response.text
          st.markdown(bot_reply)

          # Добавяне на отговора към историята
          st.session_state.messages.append(
              {"role": "assistant", "content": bot_reply}
          )
        except Exception as e:
          st.error(f"Възникна грешка: {e}")
else:
  st.info("Моля, въведете вашия Gemini API ключ, за да стартирате чатбота.")
