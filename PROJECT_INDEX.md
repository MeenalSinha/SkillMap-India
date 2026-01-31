# SkillMap India - Complete Project Index

**Quick navigation to every file and its purpose**

---

## 🚀 Getting Started (Read These First)

| File | Purpose | Lines | Priority |
|------|---------|-------|----------|
| [README.md](README.md) | Complete overview + Judge Guide | 500+ | ⭐⭐⭐ |
| [QUICKSTART.md](QUICKSTART.md) | 10-minute setup guide | 150+ | ⭐⭐⭐ |
| [WINNING_FORMULA.md](WINNING_FORMULA.md) | The 3 critical features | 200+ | ⭐⭐⭐ |

---

## 📖 Documentation Files

### For Judges & Evaluators
| File | Purpose | When to Read |
|------|---------|--------------|
| [JUDGE_GUIDE.md](JUDGE_GUIDE.md) | Complete evaluation guide | Before evaluation |
| [PRE_DEMO_CHECKLIST.md](PRE_DEMO_CHECKLIST.md) | Pre-demo verification | Before presenting |
| [WINNING_FORMULA.md](WINNING_FORMULA.md) | The 3 winners explained | To understand differentiators |

### For Developers
| File | Purpose | When to Read |
|------|---------|--------------|
| [QUICKSTART.md](QUICKSTART.md) | Setup in 10 minutes | First time setup |
| [DEPLOYMENT.md](DEPLOYMENT.md) | Production deployment | When deploying |
| [ARCHITECTURE.md](ARCHITECTURE.md) | System architecture | Understanding structure |
| [API_DOCUMENTATION.md](API_DOCUMENTATION.md) | API endpoints | Integrating with API |
| [TESTING_GUIDE.md](TESTING_GUIDE.md) | Testing strategies | Writing tests |

### Project Information
| File | Purpose | Content |
|------|---------|---------|
| [FEATURES.md](FEATURES.md) | Implementation details | All 8 features explained |
| [IMPROVEMENTS.md](IMPROVEMENTS.md) | v2.0 enhancements | Before/after comparison |
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Complete overview | Everything in one place |
| [CHANGELOG.md](CHANGELOG.md) | Version history | What changed when |
| [CONTRIBUTING.md](CONTRIBUTING.md) | How to contribute | For open source contributors |

### Technical References
| File | Purpose | Use Case |
|------|---------|----------|
| [COMPATIBILITY_REPORT.md](COMPATIBILITY_REPORT.md) | File compatibility verification | Checking setup |
| [DIRECTORY_STRUCTURE.txt](DIRECTORY_STRUCTURE.txt) | Visual file tree | Understanding layout |

---

## 💻 Source Code Files

### Backend (Python/FastAPI)

| File | Lines | Purpose | Key Features |
|------|-------|---------|--------------|
| [main.py](backend/main.py) | 500+ | FastAPI application | 15+ API endpoints, CORS, docs |
| [ai_engine.py](backend/ai_engine.py) | 400+ | **Recommendation engine** ⭐ | Scoring, pathways, explainability |
| [conversational_ai.py](backend/conversational_ai.py) | 200+ | Chat AI service | OpenAI integration, context |
| [models.py](backend/models.py) | 250+ | Database models | 9 tables, relationships |
| [schemas.py](backend/schemas.py) | 150+ | Pydantic schemas | Request/response validation |
| [database.py](backend/database.py) | 50+ | DB configuration | SQLAlchemy setup, sessions |
| [seed_data.py](backend/seed_data.py) | 300+ | Sample data loader | 15 skills, 15 jobs, 10 regions |

**Backend Configuration:**
- [requirements.txt](backend/requirements.txt) - Python dependencies
- [.env.example](backend/.env.example) - Environment template

---

### Frontend (React/JavaScript)

#### Core Files
| File | Lines | Purpose |
|------|-------|---------|
| [App.jsx](frontend/src/App.jsx) | 80+ | Main app, routing |
| [main.jsx](frontend/src/main.jsx) | 10+ | React entry point |
| [index.css](frontend/src/index.css) | 50+ | Global styles (Tailwind) |

#### Components
| File | Lines | Purpose | Key Features |
|------|-------|---------|--------------|
| [Onboarding.jsx](frontend/src/components/Onboarding.jsx) | 340+ | User registration | 4-step flow, SDG badges |
| [Dashboard.jsx](frontend/src/components/Dashboard.jsx) | 250+ | Main dashboard | Stats, Judge card, badges |
| [Recommendations.jsx](frontend/src/components/Recommendations.jsx) | 420+ | **AI recommendations** ⭐⭐ | 3 critical features |
| [RegionalDemand.jsx](frontend/src/components/RegionalDemand.jsx) | 380+ | Market analysis | Charts, demand scores |
| [Chat.jsx](frontend/src/components/Chat.jsx) | 280+ | AI chat | OpenAI, suggestions |

#### Services
| File | Lines | Purpose |
|------|-------|---------|
| [api.js](frontend/src/services/api.js) | 100+ | API client | All API calls (Axios) |

#### Configuration
| File | Purpose |
|------|---------|
| [package.json](frontend/package.json) | NPM dependencies |
| [vite.config.js](frontend/vite.config.js) | Vite configuration |
| [tailwind.config.js](frontend/tailwind.config.js) | Tailwind setup |
| [postcss.config.js](frontend/postcss.config.js) | PostCSS config |
| [index.html](frontend/index.html) | HTML entry |
| [.env.example](frontend/.env.example) | Frontend env template |

---

## 🔧 Scripts & Tools

| File | Purpose | Usage |
|------|---------|-------|
| [start.sh](start.sh) | One-command startup | `./start.sh` |
| [verify_compatibility.sh](verify_compatibility.sh) | Compatibility check | `bash verify_compatibility.sh` |

---

## 📋 Other Files

| File | Purpose |
|------|---------|
| [.gitignore](.gitignore) | Git exclusions |
| [LICENSE](LICENSE) | MIT License |

---

## 🎯 The 3 Critical Features (Where They Are)

### ⭐ Feature 1: "Why This Skill?" Explainability
**File:** `frontend/src/components/Recommendations.jsx`  
**Search for:** "Why This Skill Was Recommended"  
**Lines:** Blue gradient box section

**What it does:**
- Prominent explanation box
- AI Explainability badge
- Multiple data-driven reasons
- Transparent scoring

---

### ⚡ Feature 2: Employability Impact Badge
**File:** `frontend/src/components/Recommendations.jsx`  
**Search for:** "Employability Impact"  
**Lines:** Badge calculation logic

**What it does:**
- High/Medium/Growing labels
- Color-coded (green/yellow/blue)
- Based on demand + competition
- Outcome confidence signal

---

### 📡 Feature 3: Low-Data Friendly Indicators
**Files:**
- `frontend/src/components/Dashboard.jsx` (header)
- `frontend/src/components/RegionalDemand.jsx` (header)

**Search for:** "Low-data friendly" or "Offline-capable"

**What it does:**
- Visible badges in headers
- Tooltips explain purpose
- Shows inclusive design
- Social impact signal

---

## 📊 File Statistics

```
Category          Files    Lines    Purpose
─────────────────────────────────────────────
Backend Code        7      2,500+   API & AI logic
Frontend Code       9      2,000+   UI & interactions
Documentation      13      2,500+   Guides & info
Configuration       6        200+   Setup files
Scripts             2        300+   Automation
─────────────────────────────────────────────
TOTAL              37      7,500+   Complete project
```

---

## 🗺️ Quick Navigation Map

```
Need to...                          → Read this file
─────────────────────────────────────────────────────
Understand the project             → README.md
Set up quickly                     → QUICKSTART.md
Understand 3 key features          → WINNING_FORMULA.md
Prepare for demo                   → PRE_DEMO_CHECKLIST.md
Evaluate for competition           → JUDGE_GUIDE.md
Deploy to production               → DEPLOYMENT.md
Understand architecture            → ARCHITECTURE.md
Use the API                        → API_DOCUMENTATION.md
Write tests                        → TESTING_GUIDE.md
Check compatibility                → COMPATIBILITY_REPORT.md
See what changed                   → CHANGELOG.md
Contribute code                    → CONTRIBUTING.md

Modify the...                       → Edit this file
─────────────────────────────────────────────────────
AI recommendation logic            → backend/ai_engine.py
Chat functionality                 → backend/conversational_ai.py
API endpoints                      → backend/main.py
Database schema                    → backend/models.py
Onboarding flow                    → frontend/src/components/Onboarding.jsx
Main dashboard                     → frontend/src/components/Dashboard.jsx
Recommendations page (CRITICAL)    → frontend/src/components/Recommendations.jsx
Regional demand page               → frontend/src/components/RegionalDemand.jsx
Chat interface                     → frontend/src/components/Chat.jsx
API calls                          → frontend/src/services/api.js
```

---

## 🎯 Priority Reading Order

### For First-Time Users
1. README.md (Judge Guide section)
2. WINNING_FORMULA.md
3. QUICKSTART.md
4. Run the app!

### For Judges/Evaluators
1. README.md (Judge Guide section)
2. JUDGE_GUIDE.md
3. WINNING_FORMULA.md
4. PRE_DEMO_CHECKLIST.md
5. Demo the app

### For Developers
1. QUICKSTART.md
2. ARCHITECTURE.md
3. API_DOCUMENTATION.md
4. Source code files
5. TESTING_GUIDE.md

### For Contributors
1. README.md
2. CONTRIBUTING.md
3. ARCHITECTURE.md
4. Source code files

---

## 📁 File Dependency Map

```
README.md
├─ Links to all other docs
├─ Entry point for everyone
└─ Most important file

WINNING_FORMULA.md
├─ Focuses on 3 features
└─ Critical for competition

backend/main.py
├─ Imports: models, schemas, database
├─ Imports: ai_engine, conversational_ai
└─ Defines all API endpoints

backend/ai_engine.py
├─ Imports: models
├─ Core recommendation logic
└─ Used by: main.py

frontend/src/components/*.jsx
├─ Import: services/api.js
├─ Import: lucide-react (icons)
└─ Import: recharts (charts)

frontend/src/services/api.js
├─ Import: axios
└─ Used by: all components
```

---

## 🔍 Finding Specific Content

### Search Patterns

**Find the explainability feature:**
```bash
grep -r "Why This Skill" frontend/src/
```

**Find API endpoints:**
```bash
grep "@app\." backend/main.py
```

**Find database models:**
```bash
grep "class.*Base" backend/models.py
```

**Find React components:**
```bash
ls frontend/src/components/
```

---

## ✅ Verification Checklist

Use this to verify you have all files:

### Core Files
- [ ] README.md
- [ ] QUICKSTART.md
- [ ] WINNING_FORMULA.md
- [ ] .gitignore
- [ ] LICENSE

### Documentation
- [ ] All 13 markdown docs present
- [ ] JUDGE_GUIDE.md exists
- [ ] API_DOCUMENTATION.md exists

### Backend
- [ ] All 7 Python files present
- [ ] requirements.txt exists
- [ ] .env.example exists

### Frontend
- [ ] All 9 JSX/JS files present
- [ ] package.json exists
- [ ] All config files exist
- [ ] .env.example exists

### Scripts
- [ ] start.sh exists
- [ ] verify_compatibility.sh exists

**Run verification:**
```bash
bash verify_compatibility.sh
```

---

## 🏆 Critical Files for Competition

**Must-review files before demo:**

1. **WINNING_FORMULA.md** - Understand the 3 features
2. **PRE_DEMO_CHECKLIST.md** - Verify everything works
3. **frontend/src/components/Recommendations.jsx** - Know where features are
4. **JUDGE_GUIDE.md** - Understand evaluation criteria

**Must-test features:**
1. "Why This Skill?" box (explainability)
2. Employability Impact badge (outcome focus)
3. Low-data friendly indicators (social impact)

---

## 📞 Quick Help

**Can't find something?**
1. Check this index first
2. Use search: `grep -r "your query" .`
3. Check DIRECTORY_STRUCTURE.txt

**File won't work?**
1. Run: `bash verify_compatibility.sh`
2. Check imports in the file
3. See COMPATIBILITY_REPORT.md

**Need to understand flow?**
1. See ARCHITECTURE.md
2. Follow imports in code
3. Check API_DOCUMENTATION.md

---

**Last Updated:** January 28, 2026  
**Total Files:** 37+  
**Total Lines:** 7,500+  
**Status:** ✅ Complete & Compatible
