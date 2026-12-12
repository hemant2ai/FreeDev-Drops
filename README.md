# 🎁 FreeDev-Drops — Verified Free Cloud Credits, AI APIs & Student Perks

[![CI Validation & Tests](https://github.com/hemant2ai/FreeDev-Drops/actions/workflows/ci.yml/badge.svg)](https://github.com/hemant2ai/FreeDev-Drops/actions/workflows/ci.yml)
[![Auto-Sync & Link Check](https://github.com/hemant2ai/FreeDev-Drops/actions/workflows/daily-check.yml/badge.svg)](https://github.com/hemant2ai/FreeDev-Drops/actions/workflows/daily-check.yml)

**A clean, scam-free, auto-updated directory of legitimate developer giveaways — free AI APIs, GPUs, cloud credits, student packs, `$0` starter stacks, open-source perks, and paid mentorship programs.**

- **Interactive Web Portal (GitHub Pages):** [`https://hemant2ai.github.io/FreeDev-Drops/`](https://hemant2ai.github.io/FreeDev-Drops/)
- **RSS Alerts Feed:** [`feed.xml`](feed.xml)
- **Master Dataset:** [`drops.csv`](drops.csv) & [`data/drops.json`](data/drops.json)
- **Suggest a New Offer:** Use the **💡 Suggest New Offer** box on the portal or [Submit on GitHub](https://github.com/hemant2ai/FreeDev-Drops/issues/new/choose)

---

## ✨ Automated & Community Features

- **6-Hour Auto-Sync & Soft-404 Link Audit:** [daily-check.yml](.github/workflows/daily-check.yml) runs every 6 hours to expire dated promos, verify official `https://` links (`--check-links` with soft-404/expired-program detection), record `Last Verified`, sync trending open-source freebies (`--sync` -> `data/oss_radar.json`), and regenerate `feed.xml` + this README.
- **💳 No Credit Card Filter & Badges:** Filter out offers requiring a credit card (`No`, `Yes`, `Student ID`) on the web portal (`?nocard=1`) or CLI (`python filter.py --no-card`).
- **In-Portal Suggestion Box + Auto-Publish Bot:** Users submit new offers directly from `index.html`; labeling an issue `approved` automatically validates, deduplicates, and publishes it via [process-suggestion.yml](.github/workflows/process-suggestion.yml).
- **🚀 $0 Starter Stacks:** Pre-built blueprints showing students and indie builders how to combine perks for a `$0/month` AI or SaaS setup.

---

## 📊 Live Snapshot

<!-- DROPS_STATS:START -->
- **Last Verified:** 2026-12-12 (UTC)
- **Total Verified Perks & Free Drops:** 59 (`53` active, `5` seasonal, `1` expiring soon)
- **Student-Focused Perks:** 18
- **Categories:** Cloud & Hosting (`14`), Student Perks (`11`), AI & LLMs (`10`), Hackathons & Swag (`8`), DevTools & CI (`7`), Startup Credits (`3`), Open Source Perks (`3`), Learning & Certs (`3`)
<!-- DROPS_STATS:END -->

---

## 🎁 Verified Free Developer Drops

<!-- DROPS_TABLE:START -->
| Title | Provider | Category | Estimated Value | Eligibility | Card Required | Status | Claim |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Google AI Studio (Gemini API Free Tier)** | Google | AI & LLMs | Free API Tier | Everyone | `No` | `Active` | [Claim](https://aistudio.google.com/) |
| **Google Cloud Always Free + $300 Trial** | Google Cloud | Cloud & Hosting | $300 Credits + Always Free | Everyone | `Yes` | `Active` | [Claim](https://cloud.google.com/free) |
| **Google Cloud for Startups** | Google Cloud | Startup Credits | Up to $200k–$350k Credits | Startups | `Yes` | `Active` | [Claim](https://cloud.google.com/startup) |
| **Kaggle Notebooks (Free GPU/TPU)** | Kaggle | AI & LLMs | Free Weekly GPU/TPU | Everyone | `No` | `Active` | [Claim](https://www.kaggle.com/code) |
| **Google Colab Free Tier** | Google | AI & LLMs | Free Cloud GPUs | Everyone | `No` | `Active` | [Claim](https://colab.research.google.com/) |
| **Hugging Face Free Spaces & Models** | Hugging Face | AI & LLMs | Free Hosting + Models | Everyone | `No` | `Active` | [Claim](https://huggingface.co/spaces) |
| **GroqCloud Free Developer Tier** | Groq | AI & LLMs | Free Fast Inference API | Everyone | `No` | `Active` | [Claim](https://console.groq.com/) |
| **GitHub Student Developer Pack** | GitHub | Student Perks | Thousands in Free Tools | Students | `Student ID` | `Active` | [Claim](https://education.github.com/pack) |
| **GitHub Copilot Free Tier & Student Pro** | GitHub | AI & LLMs | Free AI Coding Assistant | Students & Everyone | `No` | `Active` | [Claim](https://github.com/features/copilot) |
| **GitHub Actions Free Minutes** | GitHub | DevTools & CI | Unlimited on Public Repos | Everyone | `No` | `Active` | [Claim](https://github.com/features/actions) |
| **GitHub Codespaces Free Quota** | GitHub | DevTools & CI | Free Monthly Cloud Dev Hours | Everyone | `No` | `Active` | [Claim](https://github.com/features/codespaces) |
| **GitHub Pages Free Hosting** | GitHub | Cloud & Hosting | Free Static Site Hosting | Everyone | `No` | `Active` | [Claim](https://pages.github.com/) |
| **Cloudflare Workers & Pages Free Tier** | Cloudflare | Cloud & Hosting | Free Edge Hosting + Workers | Everyone | `No` | `Active` | [Claim](https://workers.cloudflare.com/) |
| **Oracle Cloud Always Free** | Oracle Cloud | Cloud & Hosting | Free ARM VMs (4 OCPU / 24GB) | Everyone | `Yes` | `Active` | [Claim](https://www.oracle.com/cloud/free/) |
| **AWS Free Tier** | Amazon Web Services | Cloud & Hosting | $100-$200 Credits + Always Free | Everyone | `Yes` | `Active` | [Claim](https://aws.amazon.com/free/) |
| **AWS Activate for Startups** | Amazon Web Services | Startup Credits | Up to $100k Credits | Startups | `Yes` | `Active` | [Claim](https://aws.amazon.com/activate/) |
| **Azure for Students** | Microsoft Azure | Student Perks | $100 Credits (No Card) | Students | `Student ID` | `Active` | [Claim](https://azure.microsoft.com/en-us/free/students/) |
| **Microsoft for Startups Founders Hub** | Microsoft | Startup Credits | Up to $150k Azure Credits | Startups | `Yes` | `Active` | [Claim](https://www.microsoft.com/en-us/startups) |
| **DigitalOcean GitHub Student Offer** | DigitalOcean | Student Perks | $200 Platform Credit | Students | `Student ID` | `Active` | [Claim](https://www.digitalocean.com/github-students) |
| **Vercel Hobby Free Tier** | Vercel | Cloud & Hosting | Free Frontend & Next.js Hosting | Everyone | `No` | `Active` | [Claim](https://vercel.com/pricing) |
| **Netlify Starter Free Tier** | Netlify | Cloud & Hosting | Free Static + Edge Hosting | Everyone | `No` | `Active` | [Claim](https://www.netlify.com/pricing/) |
| **Render Free Web Services** | Render | Cloud & Hosting | Free Web Apps & Static Sites | Everyone | `No` | `Active` | [Claim](https://render.com/pricing) |
| **Supabase Free Plan** | Supabase | Cloud & Hosting | Free Postgres + Auth + Storage | Everyone | `No` | `Active` | [Claim](https://supabase.com/pricing) |
| **Neon Serverless Postgres Free Tier** | Neon | Cloud & Hosting | Free Serverless Postgres | Everyone | `No` | `Active` | [Claim](https://neon.tech/pricing) |
| **MongoDB Atlas Free & Student Credits** | MongoDB | Cloud & Hosting | Free M0 Cluster + $50 Student | Everyone & Students | `No` | `Active` | [Claim](https://www.mongodb.com/students) |
| **JetBrains Free Educational Licenses** | JetBrains | Student Perks | All Pro IDEs Free | Students & Educators | `Student ID` | `Active` | [Claim](https://www.jetbrains.com/community/education/) |
| **Figma Education Free Plan** | Figma | Student Perks | Free Figma Professional | Students & Educators | `Student ID` | `Active` | [Claim](https://www.figma.com/education/) |
| **Notion Plus Education Plan** | Notion | Student Perks | Free Notion Plus | Students & Educators | `Student ID` | `Active` | [Claim](https://www.notion.so/product/notion-for-education) |
| **Canva for Education** | Canva | Student Perks | Free Design Suite | Students & Teachers | `Student ID` | `Active` | [Claim](https://www.canva.com/education/) |
| **Namecheap Free Domain (GitHub Pack)** | Namecheap | Student Perks | 1 Year Free .me Domain + SSL | Students | `Student ID` | `Active` | [Claim](https://nc.me/) |
| **Tailscale Personal Free Plan** | Tailscale | DevTools & CI | Free Mesh VPN (100 Devices) | Everyone | `No` | `Active` | [Claim](https://tailscale.com/pricing) |
| **Sentry Developer & Open Source Plan** | Sentry | Open Source Perks | Free Error Monitoring | Everyone & OSS | `No` | `Active` | [Claim](https://sentry.io/for/open-source/) |
| **1Password for Open Source** | 1Password | Open Source Perks | Free Team Password Manager | Open Source | `No` | `Active` | [Claim](https://github.com/1Password/1password-teams-open-source) |
| **Algolia Open Source DocSearch** | Algolia | Open Source Perks | Free Docs Search | Open Source | `No` | `Active` | [Claim](https://docsearch.algolia.com/) |
| **Postman Student Expert Program** | Postman | Student Perks | Free Badges & API Training | Students | `No` | `Active` | [Claim](https://www.postman.com/student-program/) |
| **Docker Personal Free Tier** | Docker | DevTools & CI | Free Docker Desktop & Hub | Everyone | `No` | `Active` | [Claim](https://www.docker.com/pricing/) |
| **Google Summer of Code (GSoC)** | Google | Hackathons & Swag | $1,500–$6,600 Paid Stipend | Students & New OSS Contributors | `No` | `Seasonal` | [Claim](https://summerofcode.withgoogle.com/) |
| **Outreachy Paid Open Source Internships** | Outreachy | Hackathons & Swag | $7,000 Paid Stipend | Underrepresented Tech Contributors | `No` | `Seasonal` | [Claim](https://www.outreachy.org/) |
| **LFX Mentorship Program** | Linux Foundation | Hackathons & Swag | Paid Stipend + Mentorship | Students & Devs | `No` | `Seasonal` | [Claim](https://mentorship.lfx.linuxfoundation.org/) |
| **Major League Hacking (MLH)** | MLH | Hackathons & Swag | Free Hackathons + Swag + Prizes | Students & Early Devs | `No` | `Active` | [Claim](https://mlh.io/seasons/2026/events) |
| **Hacktoberfest Annual Event** | DigitalOcean & Community | Hackathons & Swag | Digital Badges + OSS Rewards | Everyone | `No` | `Seasonal` | [Claim](https://hacktoberfest.com/) |
| **freeCodeCamp Free Certifications** | freeCodeCamp | Learning & Certs | 100% Free Verified Certs | Everyone | `No` | `Active` | [Claim](https://www.freecodecamp.org/) |
| **CS50 Free OpenCourseWare** | Harvard University | Learning & Certs | Free World-Class CS Courses | Everyone | `No` | `Active` | [Claim](https://cs50.harvard.edu/) |
| **Full Stack Open** | University of Helsinki | Learning & Certs | Free Full-Stack Course + Cert | Everyone | `No` | `Active` | [Claim](https://fullstackopen.com/en/) |
| **OpenRouter Free Models (:free)** | OpenRouter | AI & LLMs | Free API Tier | Everyone | `No` | `Active` | [Claim](https://openrouter.ai/models) |
| **Cerebras Inference Free Tier** | Cerebras | AI & LLMs | Free Fast Inference API | Everyone | `No` | `Active` | [Claim](https://cloud.cerebras.ai/) |
| **Mistral La Plateforme Free Tier** | Mistral AI | AI & LLMs | Free Experiment API | Everyone | `No` | `Active` | [Claim](https://console.mistral.ai/) |
| **Upstash Free Serverless Redis & QStash** | Upstash | Cloud & Hosting | Free Redis + Kafka/QStash | Everyone | `No` | `Active` | [Claim](https://upstash.com/pricing) |
| **Turso Free Edge SQLite (LibSQL)** | Turso | Cloud & Hosting | 500 DBs + 9GB Free | Everyone | `No` | `Active` | [Claim](https://turso.tech/pricing) |
| **Resend Free Transactional Email API** | Resend | DevTools & CI | 3,000 Emails/Mo Free | Everyone | `No` | `Active` | [Claim](https://resend.com/pricing) |
| **Clerk Free Auth Tier** | Clerk | DevTools & CI | 10,000 MAUs Free | Everyone | `No` | `Active` | [Claim](https://clerk.com/pricing) |
| **PostHog Free Product Analytics** | PostHog | DevTools & CI | 1M Events/Mo Free | Everyone | `No` | `Active` | [Claim](https://posthog.com/pricing) |
| **Appwrite Cloud Free Plan** | Appwrite | Cloud & Hosting | Free BaaS + Auth + DB | Everyone | `No` | `Active` | [Claim](https://appwrite.io/pricing) |
| **Cursor Pro for Students** | Cursor | Student Perks | Free 1-Yr Student Pro | Students | `Student ID` | `Active` | [Claim](https://cursor.com/students) |
| **MLH Fellowship (Spring 2027)** | Major League Hacking | Hackathons & Swag | Paid Remote Fellowship | Students & Early Devs | `No` | `Expiring Soon` | [Claim](https://fellowship.mlh.io/) |
| **Microsoft Imagine Cup (2027)** | Microsoft | Hackathons & Swag | Prizes + Azure Credits | Students | `No` | `Active` | [Claim](https://imaginecup.microsoft.com/) |
| **GitHub Campus Experts** | GitHub Education | Student Perks | Training + Swag + Event Grants | Students | `Student ID` | `Seasonal` | [Claim](https://education.github.com/experts) |
| **Devfolio Live Hackathons** | Devfolio | Hackathons & Swag | Bounties + Cash Prizes | Everyone | `No` | `Active` | [Claim](https://devfolio.co/hackathons) |
| **Kaggle Active AI/ML Competitions** | Kaggle | AI & LLMs | Cash Prizes + Medals | Everyone | `No` | `Active` | [Claim](https://www.kaggle.com/competitions) |
<!-- DROPS_TABLE:END -->

---

## 💻 Run Locally

Zero external packages required (Python standard library only):

```bash
git clone https://github.com/hemant2ai/FreeDev-Drops.git
cd FreeDev-Drops

# 1. Refresh statuses, sync OSS radar, check links, and export JSON/RSS
python updater.py --sync

# 2. Search & filter from terminal
python filter.py --no-card
python filter.py --eligibility Students
python filter.py --category "AI & LLMs"

# 3. View category stats
python stats.py

# 4. Launch the interactive portal locally
python -m http.server 8000
```

⭐ **If FreeDev-Drops helped you save money or claim free developer credits, star and share it!**
---

## Mandatory Disclaimers & Open-Source Limitations

- **Open-Source Public Aggregation Only:** Entries, scores, and resource links are compiled automatically from public documentation, open-source repositories, and third-party vendor pages at sync time.
- **No Warranty & Subject to Change:** Free-tier limits, API credits, pricing models, benchmarks, and software licenses change frequently without notice. This project is provided **"as-is"** without guarantees of uptime, accuracy, or fitness for a particular purpose.
- **Verify Terms & Licensing Independently:** Always review each provider's official Terms of Service, privacy policy, and open-source license before production or commercial adoption. Trademarks belong to their respective owners.
