# Engineering Assistantships USA

A free website that lists **funded MS and PhD positions in engineering** at universities in the United States and Canada: civil, structural, geotechnical, transportation, construction, environmental, water resources, mechanical, aerospace, electrical, computer engineering and robotics, chemical, materials, biomedical, industrial and systems, energy and nuclear, and agricultural and biological engineering. It updates itself every day.

Live site: <https://nareshkhanal.com.np/engineering-assistantships-usa/>
Sister site for agriculture, forestry and the environment: <https://nareshkhanal.com.np/grad-assistantships-usa/>

**New here? Read [SETUP.md](SETUP.md).**

## How it works

```
 Every day GitHub runs the robot (.github/workflows/update.yml):

 1. COLLECT   engineering job boards and communities (iMechanica, CFD Online, AEESP, CSDMS, CUAHSI),
              the ES_JOBS_NET list, department pages
              + about 30 Tavily web searches a day (rotating through ~55 engineering topics)
              + positions visitors submit through GitHub Issues
              + links you add to data/add_urls.txt
                       │
 2. FILTER    cheap keyword rules drop obvious non-graduate jobs (saves AI quota)
                       │
 3. CHECK     Gemini AI reads each NEW page once and returns every specific, open,
              US/Canada engineering graduate position on it, with deadline, funding,
              eligibility and a short summary. (No key? keyword rules are used instead.)
                       │
 4. PUBLISH   data/listings.json + data/listings.csv  →  website (index.html)
              expired positions removed; published pages re-checked every week
                       │
 5. PAGES     every position gets its own page p/<id>/ with a share picture (pipeline/pages.py).
```

Most settings live in `pipeline/config.py` (fields, job boards, search topics, daily budgets).
This repository uses the same engine as Grad Assistantships USA, without the Facebook posting.
