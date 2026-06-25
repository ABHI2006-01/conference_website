# GCP NextGen Summit 2026 - Conference Website

A high-fidelity, premium 1-day developer conference informational website built with a modern Python + Flask backend and a responsive, high-performance HTML/CSS/JS frontend.

The event focuses on **Google Cloud Technologies** (Generative AI, Big Query, Serverless, Cloud Spanner, and Kubernetes) and is scheduled for **June 25, 2026**.

---

## Features

1. **Home Page**: Displays date, location, event statistics, tracks, and a chronological conference timetable.
2. **Talk Schedule**: Includes exactly **10 technical talks**, each detailing:
   - Unique Session ID
   - Start and End Times
   - Category (AI & Data or Cloud Infrastructure & Modernization)
   - Title & Detailed Description
   - 1 or 2 Expert Speakers (with First/Last names and LinkedIn profiles)
3. **Personal Itinerary Builder (Bookmarking System)**:
   - Interactive bookmark buttons (bookmark icon) on each talk card.
   - Saves bookmarked sessions dynamically on the client side using browser `localStorage` (persists after refresh).
   - Shows a live bookmark count indicator in the navbar header.
   - Clicking the navbar saved counter or the **My Itinerary** track button instantly filters the timeline view to display only your selected sessions.
4. **Structured Timetable**: Incorporates morning/afternoon coffee breaks and an explicit **60-minute Lunch Break** (12:35 PM - 01:35 PM) between morning and afternoon sessions.
5. **Instant Client-Side Filtering & Search**: Real-time filtering by category, speaker, or title keywords with clean CSS fade/slide animations.
6. **Robust Server-Side Fallback**: Full search/category filtering implemented in the Python/Flask controller for browsers with JavaScript disabled or for shareable URL links.
7. **Premium Design Language**: Modern dark-theme glassmorphism, glowing accents, CSS variable tokens, and responsive mobile-first grid layouts.

---

## Tech Stack
- **Server Side**: Python 3, Flask
- **Client Side**: HTML5 (Semantic), Vanilla CSS (Modern CSS properties, Glassmorphism, animations), Vanilla JavaScript

---

## Directory Structure

```text
├── app.py                  # Flask Application Server (Dummy data + Routing logic)
├── requirements.txt        # Python dependency specifications
├── README.md               # Setup and project documentation (this file)
├── templates/
│   ├── base.html           # Main HTML boilerplate & header/footer structures
│   └── index.html          # Conference homepage with stats, search & timeline schedule
└── static/
    ├── css/
    │   └── style.css       # Custom modern CSS styling tokens & layout rules
    └── js/
        └── main.js         # Client-side real-time filtering, search, & bookmarking controller
```

---

## Setup & Running the Application

### 1. Prerequisites
- **Python**: Make sure Python 3.10+ is installed on your system. You can verify this by running:
  ```bash
  python --version
  ```

### 2. Create and Activate Virtual Environment
Navigate to the project root directory and run the following command to initialize a local virtual environment:

**Windows (PowerShell/CMD):**
```powershell
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies
Install Flask using the project's dependency manifest:
```bash
pip install -r requirements.txt
```

### 4. Run the Server
Launch the Flask development server:
```bash
python app.py
```
By default, the application will start on **`http://localhost:5000`**. Open this URL in your web browser.

---

## How to Customize and Make Changes

### 1. Modify or Add Talks / Speakers
To edit the schedule, add a talk, or change speaker details:
1. Open [app.py](file:///c:/Users/abhin/OneDrive/Desktop/conference-website/app.py).
2. Locate the `SPEAKERS` dictionary to add/modify speaker metadata (First name, Last name, LinkedIn URL).
3. Locate the `TALKS` list of dictionaries. You can edit existing elements or append new ones. Ensure that:
   - Each talk has a unique `id`.
   - `speakers` references valid speaker dictionaries.
   - `category` is set to `1` (AI & Data Engineering) or `2` (Cloud Infrastructure & Modernization).
   - Times are set using `"start_time"` and `"end_time"`.

### 2. Change Category Tracks
If you want to rename the categories:
1. Open [app.py](file:///c:/Users/abhin/OneDrive/Desktop/conference-website/app.py) and update the `CATEGORIES` dictionary:
   ```python
   CATEGORIES = {
       1: "AI & Data Engineering",
       2: "Cloud Infrastructure & Modernization"
   }
   ```
2. Open [templates/index.html](file:///c:/Users/abhin/OneDrive/Desktop/conference-website/templates/index.html) and adjust the filter button text or icons in the category-filters section if necessary.

### 3. Update Aesthetics or Theme Colors
Color variables and typography tokens are isolated at the root of the stylesheet.
1. Open [static/css/style.css](file:///c:/Users/abhin/OneDrive/Desktop/conference-website/static/css/style.css).
2. Edit the `:root` pseudo-class variable tokens:
   - To change core brand color, update `--gcp-blue`.
   - To adjust backgrounds or glass-card strengths, modify `--bg-base` or `--bg-surface`.
   - To update typography, load a different Google Font family in [templates/base.html](file:///c:/Users/abhin/OneDrive/Desktop/conference-website/templates/base.html) and assign it to `--font-heading` or `--font-body`.
