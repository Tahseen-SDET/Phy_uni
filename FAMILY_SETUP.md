# Family setup: AI tutor and Google Drive sync

Both features are optional, need no server, and are switched on in **Family & Settings** behind a **parent PIN**.
Neither the tutor key nor the PIN ever goes into backups or synced files.

## 1. Parent PIN

Open **Family & Settings → AI tutor and parent controls**, choose a 4–8 digit PIN, and enter it twice.
The controls lock again after 10 minutes, or when you press **Lock**.
If you forget the PIN, **Forgot the PIN?** removes the PIN *and* the tutor key from that device (conversations are kept), so nothing protected is exposed.

## 2. AI tutor (your own Anthropic API key)

1. Sign in at **console.anthropic.com**, add some credit, and **set a monthly spending limit** there.
2. Create an API key (it starts with `sk-ant-`).
3. In Pocket Uni, unlock the parent controls, paste the key, press **Save key**, then **Test the key**.
4. Tick **Turn on the AI tutor**. Choose the model (Haiku is fast and cheapest; Sonnet reasons better and costs more) and the number of questions per learner per day (default 20).

What the tutor does
- Practice problems get an **Ask the tutor** button. It is off during exit checks and exams.
- The tutor sees the problem, the learner's attempts and the course hints. It guides with questions and does not give the answer to an unsolved problem. If a reply contains the answer anyway, the app has it rewritten, and if that still leaks, replaces it with a safe nudge.
- It follows child-safety rules: physics only, no personal details, and it directs the learner to a trusted adult if they seem upset or unsafe.
- Every conversation is saved. Read them under the parent controls (and in the parent view, if you use sync).

Notes
- The key is stored only in this browser on this device; set it up on each device you want the tutor on. Anyone with the device and its browser developer tools could read it, which is why the spending limit matters.
- The tutor needs an internet connection; everything else still works offline.

## 3. Google Drive sync and the parent view

Each learner's progress is saved to a **private, hidden Pocket Uni folder in your own Google Drive** (Google's app-data folder, which only this app can see). Sign in with the **same Google account on every device**. The app only asks for access to that one folder, never your other Drive files.

Sync works in the installed web app at **https://tahseen-sdet.github.io/Phy_uni/**, not in the downloaded single-file version.

### One-time Google setup (about 10 minutes)

1. Go to **console.cloud.google.com** and create a project, e.g. "Pocket Uni".
2. **APIs & Services → Library**: find **Google Drive API** and press **Enable**.
3. **Google Auth Platform** (OAuth consent screen):
   - **Branding**: app name "Pocket Uni" and your email.
   - **Audience**: choose **External**. While it is in **Testing**, add every Google account the family will sign in with as a **test user** (only those accounts can sign in, which is what you want).
   - **Data access**: add the scope `https://www.googleapis.com/auth/drive.appdata`. It is a non-sensitive scope, so Google app verification is not required.
4. **Clients → Create client** → type **Web application**:
   - **Authorized JavaScript origins**: `https://tahseen-sdet.github.io`
   - Create it and copy the **Client ID** (it ends in `.apps.googleusercontent.com`). No client secret is needed.
5. Either paste the client ID into **Family & Settings → Sync with Google Drive → Parent setup → Save client ID** on each device, or put it in `content/config.json` (`"googleClientId"`) and push, so every device has it automatically. A client ID is not a secret.

Changes in Google's console can take from a few minutes to a few hours to take effect.

### Using it

- Press **Connect Google Drive** (first time) or **Sync now**. While signed in, the app also syncs every few minutes and when it goes into the background. Google sign-ins last about an hour; after that, press **Sync now** to sign in again.
- Progress from different devices is combined: completed days, attempts, predictions and tutor chats are kept from both; edited things (notes, current week, settings) take the most recent version.
- Each learner has their own file. If Drive already holds a *different-named* learner in the same slot, the app asks before combining, so two children are never mixed up.
- **Parent view** (in Parent setup) lists every learner on the account with their year, completed days, the last 7 days' practice, exam results and tutor conversations. **Add … to this device** brings a learner onto a new device.
- **Disconnect Google Drive** signs this device out; the Drive copy is kept.
