import streamlit as st
import os
from supabase import create_client
from urllib.parse import urlparse, parse_qs, quote
import re

st.set_page_config(page_title="Bestie for Life 💗", page_icon="💗", layout="wide")

# ---------- Theme ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&display=swap');
html, body, [class*="css"] { font-family: 'Nunito', sans-serif; }
.stApp { background: linear-gradient(180deg, #fff0f6 0%, #fffafd 45%, #ffffff 100%); }
h1, h2, h3 { color: #a83269 !important; }
p, label, .stMarkdown { color: #6f3652; }
div.stButton > button {
  background: #e88bb5; color: white; border: 0; border-radius: 22px;
  padding: .55rem 1.2rem; font-weight: 800;
}
div.stButton > button:hover { background: #d96b9d; color: white; }
[data-testid="stSidebar"] { background: #ffe2ef; }
.bfl-hero {
  background: linear-gradient(120deg, #ffd6e8, #fff5fa);
  border: 1px solid #f7c3da; border-radius: 24px; padding: 28px;
  text-align: center; margin-bottom: 18px;
}
.bfl-hero h1 { font-size: 2.4rem; margin-bottom: 4px; }
.bfl-small { color: #99516f; font-size: .95rem; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="bfl-hero">
  <h1>💗 Bestie for Life 💗</h1>
  <div class="bfl-small">Two besties. A thousand memories. Forever.</div>
</div>
""", unsafe_allow_html=True)

# ---------- Configuration ----------
def get_config():
    try:
        return (
            st.secrets["SUPABASE_URL"],
            st.secrets["SUPABASE_SERVICE_ROLE_KEY"],
            st.secrets["APP_PASSWORD"],
        )
    except Exception:
        st.error(
            "The app still needs its private settings. Add SUPABASE_URL, "
            "SUPABASE_SERVICE_ROLE_KEY and APP_PASSWORD in Streamlit → "
            "App settings → Secrets. See README.md for setup."
        )
        st.stop()

supabase_url, supabase_key, app_password = get_config()
supabase = create_client(supabase_url, supabase_key)

# Shared password is a simple private MVP gate. Both besties use the same password.
if "unlocked" not in st.session_state:
    st.session_state.unlocked = False

if not st.session_state.unlocked:
    st.subheader("🔐 Just for our friendship")
    st.write("This private space is for you and your bestie.")
    entered = st.text_input("Our private password", type="password")
    if st.button("Enter our space 💗", use_container_width=True):
        if entered and entered == app_password:
            st.session_state.unlocked = True
            st.rerun()
        else:
            st.error("That password doesn't match. Try again.")
    st.caption("Keep your shared password private. Anyone who has it can enter.")
    st.stop()

# ---------- Helpers ----------
def save_record(table, payload):
    return supabase.table(table).insert(payload).execute()

def get_records(table, order_col="created_at"):
    return supabase.table(table).select("*").order(order_col, desc=True).execute().data or []

def valid_http_url(url):
    try:
        p = urlparse(url.strip())
        return p.scheme in ("http", "https") and bool(p.netloc)
    except Exception:
        return False

def video_embed(platform, url):
    host = (urlparse(url).hostname or "").lower().removeprefix("www.")
    path = urlparse(url).path
    if platform == "YouTube":
        video_id = ""
        if host in ("youtu.be",):
            video_id = path.strip("/").split("/")[0]
        elif host in ("youtube.com", "m.youtube.com"):
            q = parse_qs(urlparse(url).query)
            if path == "/watch":
                video_id = q.get("v", [""])[0]
            else:
                m = re.match(r"/(?:shorts|embed)/([^/]+)", path)
                if m:
                    video_id = m.group(1)
        if re.fullmatch(r"[A-Za-z0-9_-]{11}", video_id):
            st.video(f"https://www.youtube.com/watch?v={video_id}")
            return True
    elif platform == "TikTok" and (host == "tiktok.com" or host.endswith(".tiktok.com")):
        m = re.search(r"/video/(\d+)", path)
        if m:
            st.components.v1.iframe(
                f"https://www.tiktok.com/player/v1/{m.group(1)}",
                height=650, scrolling=True
            )
            return True
    elif platform == "Facebook" and (host == "facebook.com" or host.endswith(".facebook.com")):
        embed = "https://www.facebook.com/plugins/video.php?href=" + quote(url, safe="") + "&show_text=false"
        st.components.v1.iframe(embed, height=550, scrolling=True)
        return True
    return False

# ---------- Navigation ----------
with st.sidebar:
    st.markdown("## 💕 Our little corner")
    page = st.radio(
        "Go to",
        ["🏠 Home", "📸 Our Memories", "🎬 Reels & Videos", "💌 Love Notes"]
    )
    st.divider()
    st.caption("Made with love, for two besties.")
    if st.button("Lock the app 🔒", use_container_width=True):
        st.session_state.unlocked = False
        st.rerun()

if page == "🏠 Home":
    st.subheader("Welcome home, Manu & Momo! 🥰")
    st.markdown(
        "<div class='bfl-hero'><h1>Manu & Momo 💗</h1>"
        "<div class='bfl-small'>Two hearts. One friendship. Forever.</div>"
        "<p><b>No matter where life takes us, we will always have each other. 💕</b></p></div>",
        unsafe_allow_html=True
    )
    # The uploaded best-friends photo is bundled with the app.
    photo_path = os.path.join(os.path.dirname(__file__), "manu_momo.jpg")
    if not os.path.exists(photo_path):
        photo_path = os.path.join(os.path.dirname(__file__), "assets", "manu_momo.jpg")
    if os.path.exists(photo_path):
        st.image(photo_path, caption="Manu & Momo — Forever Besties ♾️", use_container_width=True)
    st.write("A private place for our photos, favourite videos and friendship notes.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Our motto", "Forever 💗")
    c2.metric("Our space", "Just us")
    c3.metric("Our memories", "Growing")
    st.info("Start by adding a photo in **Our Memories**, a video in **Reels & Videos**, or a note in **Love Notes**.")

elif page == "📸 Our Memories":
    st.subheader("📸 Our beautiful memories")
    st.write("Upload a picture and give the memory a little caption.")
    with st.form("upload_photo_form", clear_on_submit=True):
        photo = st.file_uploader("Choose a photo", type=["jpg", "jpeg", "png", "webp"])
        caption = st.text_input("Caption", placeholder="That day we laughed all afternoon…")
        uploader = st.text_input("Your name", placeholder="Your first name or nickname")
        submitted = st.form_submit_button("Save our memory 💗")
    if submitted:
        if not photo:
            st.warning("Please choose a picture first.")
        else:
            try:
                ext = photo.name.rsplit(".", 1)[-1].lower()
                path = f"memories/{__import__('uuid').uuid4().hex}.{ext}"
                supabase.storage.from_("bestie-memories").upload(
                    path, photo.getvalue(),
                    {"content-type": photo.type or "image/jpeg", "upsert": "false"}
                )
                public_url = supabase.storage.from_("bestie-memories").get_public_url(path)
                save_record("memories", {
                    "caption": caption,
                    "uploaded_by": uploader,
                    "image_path": path,
                    "image_url": public_url
                })
                st.success("Memory saved! 💕")
                st.rerun()
            except Exception as e:
                st.error("Couldn't save that photo. Check the Supabase setup in README.md.")
                st.caption(str(e))

    st.divider()
    memories = get_records("memories")
    if not memories:
        st.info("Your photo gallery is waiting for its first memory.")
    else:
        cols = st.columns(2)
        for i, item in enumerate(memories):
            with cols[i % 2]:
                st.image(item["image_url"], use_container_width=True)
                if item.get("caption"):
                    st.markdown(f"**{item['caption']}**")
                if item.get("uploaded_by"):
                    st.caption(f"Added by {item['uploaded_by']}")

elif page == "🎬 Reels & Videos":
    st.subheader("🎬 Our favourite reels")
    with st.form("video_form", clear_on_submit=True):
        platform = st.selectbox("Platform", ["TikTok", "YouTube", "Facebook"])
        title = st.text_input("Video title or note", placeholder="Our favourite funny video")
        video_url = st.text_input("Paste the video link")
        added_by = st.text_input("Added by", placeholder="Your name or nickname")
        submitted = st.form_submit_button("Save video link 💗")
    if submitted:
        if not valid_http_url(video_url):
            st.warning("Please paste a valid link beginning with https://")
        else:
            host = (urlparse(video_url).hostname or "").lower().removeprefix("www.")
            allowed = (
                (platform == "TikTok" and (host == "tiktok.com" or host.endswith(".tiktok.com"))) or
                (platform == "YouTube" and host in ("youtube.com", "m.youtube.com", "youtu.be")) or
                (platform == "Facebook" and (host == "facebook.com" or host.endswith(".facebook.com")))
            )
            if not allowed:
                st.warning("That link doesn't appear to match the selected platform.")
            else:
                try:
                    save_record("videos", {
                        "platform": platform, "title": title,
                        "url": video_url.strip(), "added_by": added_by
                    })
                    st.success("Video link saved! 💗")
                    st.rerun()
                except Exception as e:
                    st.error("Couldn't save the video link. Check the database setup.")
                    st.caption(str(e))

    st.divider()
    videos = get_records("videos")
    if not videos:
        st.info("Add a TikTok, YouTube Short or Facebook Reel to start your collection.")
    for item in videos:
        with st.container(border=True):
            st.markdown(f"**{item.get('platform', 'Video')}** — {item.get('title') or 'Our saved video'}")
            if item.get("added_by"):
                st.caption(f"Added by {item['added_by']}")
            if not video_embed(item["platform"], item["url"]):
                st.markdown(f"[Open video on {item['platform']}]({item['url']})")
                st.caption("This platform/link doesn't provide an embeddable player here, so open it on the original platform.")

elif page == "💌 Love Notes":
    st.subheader("💌 Little notes for my bestie")
    with st.form("note_form", clear_on_submit=True):
        author = st.text_input("From", placeholder="Your name or nickname")
        note = st.text_area("Write a message", placeholder="Thank you for being my bestie…")
        submitted = st.form_submit_button("Save our note 💗")
    if submitted:
        if not note.strip():
            st.warning("Write a little note first.")
        else:
            try:
                save_record("notes", {"author": author, "body": note.strip()})
                st.success("Your note is saved. 💕")
                st.rerun()
            except Exception as e:
                st.error("Couldn't save the note. Check the database setup.")
                st.caption(str(e))

    st.divider()
    notes = get_records("notes")
    if not notes:
        st.info("No notes yet. Leave the first one!")
    for item in notes:
        with st.container(border=True):
            st.markdown(f"💗 **{item.get('author') or 'A bestie'} says:**")
            st.write(item["body"])

st.divider()
st.markdown("<center>💗 Bestie for Life — best friends, forever.</center>", unsafe_allow_html=True)
