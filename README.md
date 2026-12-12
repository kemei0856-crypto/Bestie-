# Bestie for Life 💗

A pink-themed Python website for Manu and Momo, built with Streamlit and Supabase.

## Files
- `app.py`: website code
- `requirements.txt`: Python packages
- `schema.sql`: database tables
- `README.md`: setup instructions
- `manu_momo.jpg`: welcome-page photo

## Set up Supabase
1. Create a free project at https://supabase.com/
2. Open SQL Editor and run the contents of `schema.sql`.
3. In Storage, create a bucket named `bestie-memories`.
4. For this starter version, make the bucket public so uploaded pictures can display. Only upload photos you are comfortable making accessible to anyone with the image URL.
5. In Project Settings -> API, copy the Project URL and `service_role` key. Keep the service-role key secret.

## Upload to GitHub
Upload `app.py`, `requirements.txt`, `schema.sql`, `README.md`, and `manu_momo.jpg` individually to the repository root. Do not upload secrets.

## Deploy on Streamlit Community Cloud
1. Visit https://share.streamlit.io/ and connect GitHub.
2. Choose this repository and `app.py`.
3. In App settings -> Secrets, add:

```toml
SUPABASE_URL = "https://YOUR-PROJECT.supabase.co"
SUPABASE_SERVICE_ROLE_KEY = "YOUR-SERVICE-ROLE-KEY"
APP_PASSWORD = "choose-a-long-private-password"
```

4. Save and deploy.

## Privacy
This starter uses one shared password for both people. Anyone who knows it can enter. The service-role key must only be stored in Streamlit Secrets, never in GitHub. The photo bucket is public in this starter setup, so do not upload sensitive photos. A stronger private-account setup should be added before using sensitive content.

## Video links
The app stores links to TikTok, YouTube and Facebook videos. Embedding depends on each platform's settings and the specific video link; some links will open on the original platform instead.
