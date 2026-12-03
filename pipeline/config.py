"""All the settings you are most likely to change live in this one file.

To add a new job board, add one entry to BOARDS.
To search for new topics, edit SEARCH_TOPICS.
"""

# ---------------------------------------------------------------------------
# Website / repository identity (used in the bot's User-Agent and on the site)
# ---------------------------------------------------------------------------
SITE_NAME = "Engineering Assistantships USA"
SITE_URL = "https://nareshkhanal.com.np/engineering-assistantships-usa/"   # where the website lives (ends with /)
REPO = "Nishani53/engineering-assistantships-usa"                          # GitHub repository (for Report links)
KEEP_CLOSED_PAGES_DAYS = 180   # a position's own page says "no longer listed" this long after it leaves the list
USER_AGENT = (
    "EngineeringAssistantshipsUSA-bot/1.0 (+free public index of US and Canadian MS/PhD positions in "
    "engineering; see the GitHub repository for contact)"
)

# ---------------------------------------------------------------------------
# Daily budgets (keep these inside the free plans)
# ---------------------------------------------------------------------------
# Tavily free plan = 1,000 credits per month. 1 basic search = 1 credit.
# 30 searches/day * 31 days = 930 credits, leaving a small safety margin.
TAVILY_SEARCHES_PER_RUN = 27   # plus one search per SITE_SEARCHES entry (3) = 30 a day
TAVILY_RESULTS_PER_SEARCH = 10

# Gemini free tier: Flash-Lite models allow a few hundred requests per day.
# Pages are only checked once (results are cached), so after the first few
# days the robot uses far fewer than this.
AI_CHECKS_PER_RUN = 220
AI_REQUESTS_PER_MINUTE = 12          # stay under the free per-minute limit
AI_MIN_CONFIDENCE = 0.6              # AI must be at least this sure to publish

# How long things live
RECHECK_PUBLISHED_AFTER_DAYS = 7      # re-open published pages weekly
RECHECK_REJECTED_AFTER_DAYS = 45      # pages can change (e.g. a lab adds a position)
MAX_AGE_WITHOUT_DEADLINE_DAYS = 120   # "open until filled" postings drop off after this
KEEP_AFTER_DEADLINE_DAYS = 120        # past-deadline positions stay in the "Past deadline" tab this long
                                      # (labs often still accept late applicants)
MAX_PENDING = 1500                    # cap on the waiting-to-be-checked queue

# ---------------------------------------------------------------------------
# Research fields shown on the website (the AI picks one of these)
# ---------------------------------------------------------------------------
FIELDS = [
    "Civil & Structural Engineering",
    "Geotechnical Engineering",
    "Transportation Engineering",
    "Construction Engineering & Management",
    "Environmental Engineering",
    "Water Resources & Coastal Engineering",
    "Mechanical Engineering",
    "Aerospace Engineering",
    "Electrical & Electronics Engineering",
    "Computer Engineering & Robotics",
    "Chemical & Biomolecular Engineering",
    "Materials Science & Engineering",
    "Biomedical Engineering",
    "Industrial & Systems Engineering",
    "Energy & Nuclear Engineering",
    "Agricultural & Biological Engineering",
    "Other engineering field",
]

# ---------------------------------------------------------------------------
# Known job boards and pages that are checked every day.
#
# kind:
#   "tamu"     - special parser for the Texas A&M Natural Resources Job Board
#   "rss"      - an RSS/Atom feed
#   "links"    - a web page; every link whose URL matches link_pattern (a
#                regular expression) is treated as one posting
#   "page"     - a single page (e.g. a lab's "open positions" page); the whole
#                page is sent to the checker as one candidate
# mixed: True if the board also lists non-graduate jobs. For mixed boards a
#        link title must look graduate-related before we spend an AI check.
# ---------------------------------------------------------------------------
BOARDS = [
    # --- Engineering communities where labs post funded positions -----------
    dict(name="iMechanica Jobs (mechanics and materials)", kind="rss",
         url="https://imechanica.org/taxonomy/term/73/feed", mixed=True),
    dict(name="CFD Online Jobs Database (fluids, aerospace, energy)", kind="links",
         url="https://www.cfd-online.com/Jobs/", link_pattern=r"cfd-online\.com/Jobs/showjob\.php\?record_id=\d+", mixed=True),
    dict(name="AEESP Job Board (environmental engineering)", kind="links",
         url="https://aeesp.org/jobs", link_pattern=r"aeesp\.org/jobs/\d+", mixed=True),
    dict(name="CSDMS Jobs (water, coastal and earth-surface engineering)", kind="links",
         url="https://csdms.colorado.edu/wiki/Jobs", link_pattern=r"csdms\.colorado\.edu/wiki/Jobs:Job-\d+", mixed=True),
    dict(name="CUAHSI Job Board (water resources)", kind="links",
         url="https://www.cuahsi.org/job-board", link_pattern=r"cuahsi\.org/job-board/[a-z0-9-]{8,}", mixed=True),

    # --- Mailing-list archives ({month} = this month and last month) --------
    dict(name="ES_JOBS_NET mailing list", kind="links",
         url="https://mailman.ucar.edu/pipermail/es_jobs_net/{month}/date.html",
         link_pattern=r"pipermail/es_jobs_net/\d{4}-[A-Za-z]+/\d+\.html", mixed=True),

    # --- Department pages ----------------------------------------------------
    dict(name="Clemson Environmental Engineering & Earth Sciences postings", kind="links",
         url="https://blogs.clemson.edu/eeesjobpostings/", link_pattern=r"blogs\.clemson\.edu/eeesjobpostings/20\d\d/", mixed=True),
    dict(name="University at Buffalo Civil, Structural & Environmental Engineering", kind="page",
         url="https://engineering.buffalo.edu/civil-structural-environmental/graduate/funded-phd-opportunities.html"),
]

# Job boards that block robots: their postings are reached through web search
# restricted to that site (each costs 1 Tavily credit per day).
SITE_SEARCHES = [
    dict(name="CFD Online Jobs Database", domain="cfd-online.com", query="PhD studentship graduate assistantship United States"),
    dict(name="AEESP Job Board", domain="aeesp.org", query="graduate student PhD MS position"),
    dict(name="iMechanica", domain="imechanica.org", query="PhD position graduate research assistant"),
]

# ---------------------------------------------------------------------------
# Web search (Tavily). Each day the robot rotates through these topics so
# that every field gets searched every few days.
# ---------------------------------------------------------------------------
SEARCH_TOPICS = [
    "structural engineering", "earthquake engineering", "structural health monitoring", "bridge engineering",
    "geotechnical engineering", "transportation engineering", "traffic safety", "pavement engineering",
    "construction engineering", "infrastructure resilience", "coastal engineering", "hydraulic engineering",
    "water resources engineering", "environmental engineering", "wastewater treatment", "drinking water treatment",
    "air quality engineering", "mechanical engineering", "solid mechanics", "fluid mechanics CFD",
    "heat transfer", "combustion", "additive manufacturing", "advanced manufacturing", "robotics",
    "control systems", "mechatronics", "aerospace engineering", "hypersonics", "propulsion",
    "power systems engineering", "power electronics", "smart grid renewable energy", "battery energy storage",
    "semiconductor devices", "photonics", "RF microwave engineering", "wireless communications engineering",
    "VLSI circuit design", "chemical engineering", "catalysis", "polymer engineering",
    "materials science engineering", "nanomaterials", "biomedical engineering", "biomechanics",
    "tissue engineering", "medical devices", "industrial engineering", "systems engineering",
    "nuclear engineering", "agricultural engineering", "mining engineering", "petroleum engineering",
]
SEARCH_PATTERNS = [
    '"graduate research assistantship" {topic}',
    '"PhD assistantship" {topic}',
    '"MS assistantship" {topic}',
    '"graduate assistantship" {topic} university',
    '"PhD position" {topic} university USA',
    '"M.S. position" {topic} university',
    'recruiting graduate students {topic} lab',
    '"MSc position" {topic} Canada university',
    '"graduate student position" {topic} Canada',
]
# Sites that are never real postings or are copies of postings elsewhere.
SEARCH_EXCLUDE_DOMAINS = [
    "linkedin.com", "indeed.com", "glassdoor.com", "ziprecruiter.com", "wikipedia.org",
    "findaphd.com", "phdportal.com", "facebook.com", "instagram.com", "x.com", "twitter.com",
    "reddit.com", "youtube.com", "quora.com", "researchgate.net", "scholarshipdb.net",
]
