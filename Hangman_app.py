import random
import streamlit as st

st.set_page_config(page_title="Hangman", page_icon="🎮", layout="centered")

WORDS = ["pastry", "cake", "tiramisu","pudding", "pancake", "churros", "truffle", "custard", "coffee", "donut", "cookies"]
MAX_LIVES = 6

stages = [
  r'''
  +---++
  |   ||
  O   ||
 /|\  ||
 / \  ||
      ||
=========
''',
    r'''
  +---++
  |   ||
  O   ||
 /|\  ||
 /    ||
      ||
=========
''',
    r'''
  +---++
  |   ||
  O   ||
 /|\  ||
      ||
      ||
=========
''',
    r'''
  +---++
  |   ||
  O   ||
 /|   ||
      ||
      ||
=========
''',
    r'''
  +---++
  |   ||
  O   ||
  |   ||
      ||
      ||
=========
''',
    r'''
  +---++
  |   ||
  O   ||
      ||
      ||
      ||
=========
''',
    r'''
  +---++
  |   ||
      ||
      ||
      ||
      ||
=========
'''
]

st.markdown("""
<style>
.stApp { background: linear-gradient(160deg, #1f3b30, #162a22); }
h1, h2, h3, p, label, span, div { color: #f1efe6; }
.word {
    font-family: 'Courier New', monospace; font-size: 2.8rem; font-weight: 700;
    letter-spacing: 0.5rem; text-align: center; color: #f2d46b;
    background: rgba(0,0,0,0.25); border-radius: 12px; padding: 14px; margin: 10px 0;
}
.hearts { text-align: center; font-size: 1.6rem; }
.wrong { text-align: center; color: #e58c7b; min-height: 1.6rem; }
div[data-testid="stHorizontalBlock"] { flex-wrap: wrap; gap: 0.3rem; justify-content: center; }
div[data-testid="stColumn"] { min-width: 3.2rem !important; flex: 0 0 auto !important; width: auto !important; }
.stButton > button { width: 100%; font-weight: 700; border-radius: 8px; }
</style>
""", unsafe_allow_html=True)

def new_game():
    st.session_state.word = random.choice(WORDS)
    st.session_state.lives = MAX_LIVES
    st.session_state.guessed = []

def guess(letter):
    st.session_state.guessed.append(letter)
    if letter not in st.session_state.word:
        st.session_state.lives -= 1

if "word" not in st.session_state:
    new_game()

word = st.session_state.word
guessed = st.session_state.guessed
lives = st.session_state.lives

display = " ".join(c if c in guessed else "_" for c in word)
wrong = [g for g in guessed if g not in word]
won = "_" not in display
lost = lives == 0

st.title("🎮 Hangman")
st.code(stages[lives], language=None)
st.markdown(f'<div class="word">{display}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="hearts">{"❤️" * lives}{"🖤" * (MAX_LIVES - lives)}</div>', unsafe_allow_html=True)
st.markdown(f'<div class="wrong">Wrong: {" ".join(wrong).upper()}</div>', unsafe_allow_html=True)

if won:
    st.success(f"🎉 You win! The word was {word}.")
    st.balloons()
elif lost:
    st.error(f"💀 You lose! The word was {word}.")
else:
    letters = "abcdefghijklmnopqrstuvwxyz"
    cols = st.columns(len(letters))
    for col, letter in zip(cols, letters):
        col.button(letter.upper(), key=letter, disabled=letter in guessed,
                   on_click=guess, args=(letter,))

st.button("🔄 New game", on_click=new_game)