# Setup guide

This takes about 20 minutes, once. After that everything runs by itself.

## 1. Get the two free keys (use your second Gmail account)

Use a different Google account from the one used for Grad Assistantships USA, so the two robots
don't share the same free limits.

**Gemini (the AI checker)**
1. Go to <https://aistudio.google.com> and sign in with your second Gmail.
2. Click **Get API key** → **Create API key**. Copy the key (it starts with `AIza`).

**Tavily (web search)**
1. Go to <https://app.tavily.com> and sign up with the same second Gmail. Choose the free plan (1,000 searches a month, no card).
2. Copy the API key from the dashboard (it starts with `tvly-`).

> Never paste keys into code, chats, issues or emails. They only go into GitHub "Secrets" (next step).

## 2. Put the keys into the repository as secrets

Repository → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**

| Name | Value |
|---|---|
| `GEMINI_API_KEY` | your Gemini key |
| `TAVILY_API_KEY` | your Tavily key |

## 3. Let the robot save its results

Repository → **Settings** → **Actions** → **General** → **Workflow permissions** → **Read and write permissions** → **Save**.

## 4. Turn on the website

Repository → **Settings** → **Pages** → **Build and deployment**:
- Source: **Deploy from a branch**
- Branch: **main**, folder **/ (root)** → **Save**

Because `Nishani53.github.io` uses the custom domain, the site appears at
**https://nareshkhanal.com.np/engineering-assistantships-usa/**.

## 5. Create two labels (for submissions and reports)

Repository → **Issues** → **Labels** → **New label**: create `submission` and `listing-problem`.

## 6. Run it for the first time

Repository → **Actions** → **Daily update** → **Run workflow** → **Run workflow**.

- The first run checks many pages, so it can take 30–60 minutes.
- When it finishes with a green tick, open `data/report.json` to see which sources worked.
- The first week the list grows quickly as the robot works through its searches.

After this, it runs by itself every morning.

---

## Everyday tasks

**Add a posting by hand.** Paste its URL on a new line in `data/add_urls.txt` and commit, or use "Submit a position" on the website.

**Add a job board.** Copy an existing line in `BOARDS` inside `pipeline/config.py` and change the name and URL:
- `kind="page"` for a single page that lists positions (a lab or department page)
- `kind="links"` with a `link_pattern` for a board where each posting has its own page
- `kind="rss"` for a feed
- `{month}` in the address (e.g. mailing-list archives) is replaced with this month and last month, like `2026-December`.

**Search other topics.** Edit `SEARCH_TOPICS` in `pipeline/config.py`.

---

## If something stops working

Start at the **Actions** tab. A green tick means the run worked; a red ✗ means a step failed. Click the run, then **update**, then the step with the ✗.

- **Didn't update today:** GitHub often starts scheduled runs several hours late. Check again later.
- **Red ✗ at Run tests:** something uploaded recently broke the code. Upload the previous version of the same files (each file's **History** button shows old versions).
- **`[AI] Daily quota reached`:** normal on busy days. The rest are checked tomorrow.
- **`[BOARD] name: FAILED`:** one source didn't answer. Normal now and then; if it fails for weeks, that site changed.
- **`API key not valid`:** make a new key (step 1) and update the secret (Settings → Secrets and variables → Actions → **Update secret**).

**Run it by hand any time:** Actions → **Daily update** → **Run workflow**.

---

## Built to run unattended (checked December 2026)

- **GitHub's 60-day rule:** the `keepalive` job in `update.yml` re-enables the workflow on every run, so GitHub never switches the robot off for inactivity.
- **AI model retirement:** the robot picks the newest available Gemini "flash-lite" model each run; if the AI fails, keyword rules take over.
- **Libraries:** `requirements.txt` caps each library below its next major version.
- **Dates:** the tests pass when the date is set to 2027–2030, including New Year and a leap day.
- **Free limits:** 30 web searches a day (about 930 a month on Tavily's free 1,000); old records trim themselves.

### Once or twice a year (5 minutes)
1. **Actions** tab: are the latest runs green?
2. Open the website: is "updated" today's or yesterday's date?
