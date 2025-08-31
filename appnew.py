# app.py
import streamlit as st
import random
import hashlib

st.set_page_config(page_title="AI Stage Play Generator", layout="centered")
st.title("🎭 AI Stage Play Script Generator — Ultra Enhanced")

# Inputs
play_title = st.text_input("Play Title", "The Unexpected Visitor")
characters_input = st.text_area("Characters (one per line)", "Alice\nBob")
setting = st.text_input("Setting", "A quiet village evening")
theme = st.text_input("Theme", "Mystery and suspense")
length_choice = st.selectbox("Length", ["Short (25 lines)", "Medium (50 lines)", "Long (80 lines)"])
mood = st.selectbox("Mood / Tone", ["Serious", "Light & Funny", "Mysterious", "Melancholic"], index=2)

# Helpers
def clean_chars(text):
    lines = [c.strip() for c in text.splitlines() if c.strip()]
    return lines if lines else ["Actor"]

def deterministic_seed(*args):
    s = "|".join(args)
    h = hashlib.md5(s.encode("utf-8")).hexdigest()
    return int(h[:8], 16)

def build_script(title, characters, setting, theme, mood, length_key, seed):
    random.seed(seed)

    # Determine number of dialogue lines
    if length_key.startswith("Short"):
        turns = 25
    elif length_key.startswith("Medium"):
        turns = 50
    else:
        turns = 80

    # Keywords from theme & setting
    setting_words = [w.strip(".,") for w in setting.split() if len(w) > 2]
    theme_words = [w.strip(".,") for w in theme.split() if len(w) > 2]

    # Actions & directions
    actions = [
        "a lamp flickers", "a distant clock chimes", "a sharp knock at the door",
        "wind whistles through the window", "footsteps approach slowly", "a curtain rustles",
        "the floor creaks", "a shadow passes quickly", "a window rattles", "a candle goes out"
    ]
    directions = [
        "(Lights dim)", "(Thunder in the distance)", "(A silence falls)", 
        "(They whisper)", "(He/she freezes)", "(They move closer)", "(A sudden pause)"
    ]
    small_touches = [
        "her voice trembles", "he laughs nervously", "she forces a smile", 
        "his hand shakes", "they exchange a worried look"
    ]

    # Dialogue generation function
    def gen_line():
        parts = []
        if random.random() < 0.5 and theme_words:
            parts.append(random.choice([
                f"I can't shake this feeling about {random.choice(theme_words)}",
                f"There seems to be something strange about {random.choice(theme_words)}",
                f"Could this {random.choice(theme_words)} be a clue?"
            ]))
        if random.random() < 0.5 and setting_words:
            parts.append(random.choice([
                f"Did you notice the {random.choice(setting_words)}?",
                f"The {random.choice(setting_words)} feels unusual tonight",
                f"Something is off with the {random.choice(setting_words)}"
            ]))
        if random.random() < 0.7:
            parts.append(random.choice([
                "I saw footprints", "Someone left a note", "A shadow moved quickly",
                "There's a hidden door", "Something is not right here"
            ]))
        if random.random() < 0.4:
            parts.append(f"({random.choice(small_touches)})")
        return "; ".join(parts).strip()

    used_lines = set()
    lines = []

    # Title & scene
    lines.append(f"Title: {title}")
    lines.append(f"Characters: {', '.join(characters)}")
    lines.append(f"Setting: {setting}")
    lines.append(f"Theme: {theme}")
    lines.append("")
    lines.append(f"Scene 1 — {mood}")
    lines.append(f"({random.choice(actions)}.)\n")

    idx = 0
    for i in range(turns):
        speaker = characters[idx % len(characters)]
        # Occasionally add stage direction
        if random.random() < 0.2 and i not in (0, turns-1):
            lines.append(f"({random.choice(directions)} — {random.choice(small_touches)})")
        else:
            # Try multiple times to avoid repeats
            for _ in range(15):
                text = gen_line()
                if text and text not in used_lines:
                    used_lines.add(text)
                    break
            lines.append(f"{speaker}: {text}.")
            idx += 1

    # Final action & curtain
    lines.append("")
    lines.append(f"({random.choice(actions)} as they exit slowly)")
    lines.append("(Curtain)")

    return "\n".join(lines)

# Generate
if st.button("Generate Script"):
    chars = clean_chars(characters_input)
    seed = deterministic_seed(play_title, ",".join(chars), setting, theme, mood)
    script_text = build_script(play_title, chars, setting, theme, mood, length_choice, seed)
    st.subheader("Generated Stage Play 🎭")
    st.text_area("Stage Play Script", script_text, height=700)

    safe_title = "".join(c for c in play_title if c.isalnum() or c in " _-").strip() or "script"
    st.download_button(
        label="Download .txt",
        data=script_text.encode("utf-8"),
        file_name=f"{safe_title}.txt",
        mime="text/plain"
    )
else:
    st.info("Fill the fields above and click 'Generate Script'. This version creates longer, varied scripts with minimal repetition.")
