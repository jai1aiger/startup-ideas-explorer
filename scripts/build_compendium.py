"""
Builder script to compile the complete 1,000 High-Demand, Easy-to-Build Startup Ideas Compendium.
Generates:
1. 1000_High_Demand_Startup_Ideas.md (Full Markdown master reference)
2. startup_ideas_explorer.html (Interactive browser with search, category tabs, and filter pills)
"""

import os
import sys
import json

# Ensure scripts dir is in sys.path
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from cat1_ai import CAT1_IDEAS
from cat2_b2b import CAT2_IDEAS
from cat3_ecommerce import CAT3_IDEAS
from cat4_devtools import CAT4_IDEAS
from cat5_nocode import CAT5_IDEAS
from cat6_localbiz import CAT6_IDEAS
from cat7_creator import CAT7_IDEAS
from cat8_hr import CAT8_IDEAS
from cat9_fintech import CAT9_IDEAS
from cat10_health import CAT10_IDEAS

CATEGORIES = [
    {
        "category_id": 1,
        "category_name": "AI Micro-SaaS & Specialized Copilots",
        "description": "Niche vertical AI assistants, automated document parsers, and prompt-to-workflow automation for high-value domain experts.",
        "ideas": CAT1_IDEAS[:100]  # Exact 100 or all >=100
    },
    {
        "category_id": 2,
        "category_name": "B2B Operations, Sales & Revenue Acceleration",
        "description": "Revenue recovery, dunning automation, onboarding accelerators, commission trackers, and sales pipeline optimization tools.",
        "ideas": CAT2_IDEAS[:100]
    },
    {
        "category_id": 3,
        "category_name": "E-Commerce, D2C & Retail Tech Solutions",
        "description": "Shopify embedded micro-apps, return-to-exchange converters, restock pings, checkout upsells, and retail operational tools.",
        "ideas": CAT3_IDEAS[:100]
    },
    {
        "category_id": 4,
        "category_name": "Developer Tools, DevOps & API Infrastructure",
        "description": "Webhook inspection relays, dead-man heartbeat monitors, .env secret vaults, mock API generators, and latency monitors.",
        "ideas": CAT4_IDEAS[:100]
    },
    {
        "category_id": 5,
        "category_name": "No-Code, Low-Code & Productivity Extensions",
        "description": "Notion-to-web publishers, Airtable client portals, Sheets-to-API generators, browser power extensions, and workflow automations.",
        "ideas": CAT5_IDEAS[:100]
    },
    {
        "category_id": 6,
        "category_name": "Local Business, SMB & Home Services Tech",
        "description": "Missed-call text-back bots, satellite estimate calculators, Google Maps geogrid rankers, QR digital tipping, and seasonal service subscriptions.",
        "ideas": CAT6_IDEAS[:100]
    },
    {
        "category_id": 7,
        "category_name": "Creator Economy, Media & Content Ops",
        "description": "Dynamic media kits, self-serve newsletter ad calendars, thumbnail contrast testers, podcast sponsor read checkers, and portfolio engines.",
        "ideas": CAT7_IDEAS[:100]
    },
    {
        "category_id": 8,
        "category_name": "HR Tech, Remote Work & Workplace Operations",
        "description": "Async standup bots, remote laptop trackers, cross-timezone meeting slot finders, anonymous pulse boxes, and onboarding roadmaps.",
        "ideas": CAT8_IDEAS[:100]
    },
    {
        "category_id": 9,
        "category_name": "FinTech, Invoicing & Financial Wellness Tools",
        "description": "Subscription cancellation finders, quarterly tax calculators, multi-currency invoicing, receipt OCR categorizers, and debt payoff planners.",
        "ideas": CAT9_IDEAS[:100]
    },
    {
        "category_id": 10,
        "category_name": "HealthTech, Wellness & Professional Services Automation",
        "description": "HIPAA consent vaults, nutritionist meal & grocery sync, PT video prescription portals, contact lens refill pings, and vet med bots.",
        "ideas": CAT10_IDEAS[:100]
    }
]

def build_markdown():
    total_ideas = sum(len(cat["ideas"]) for cat in CATEGORIES)
    lines = []
    lines.append("# The 1,000 High-Demand, Easy-to-Build Startup Product Ideas Compendium")
    lines.append(f"\n> **Total Curated Ideas:** {total_ideas} | **Categories:** 10 (100 ideas per category) | **Validation Criteria:** High Customer Demand, Low MVP Build Complexity, Fast Time-to-Revenue.\n")
    lines.append("## Executive Summary & Selection Philosophy\n")
    lines.append("Every startup idea in this compendium has been vetted against three pragmatic rules of thumb:")
    lines.append("1. **High Customer Demand:** Solves a bleeding-neck operational headache or revenue leak where buyers already spend money or lose hours daily.")
    lines.append("2. **Low Build Complexity (Easy to Build):** Can be built as a lean MVP in 2 to 5 days using modern stacks (Next.js, Supabase, Tailwind, Stripe, Chrome Extensions, or Webhook microservices).")
    lines.append("3. **Direct Path to Revenue:** Clear pricing power ($19-$199/month B2B SaaS, usage fee, or high-converting one-time purchase) without needing millions of free users to survive.\n")
    lines.append("---\n")
    lines.append("## Table of Contents\n")
    for cat in CATEGORIES:
        lines.append(f"- [Category {cat['category_id']}: {cat['category_name']} ({len(cat['ideas'])} Ideas)](#category-{cat['category_id']}-{cat['category_name'].lower().replace(' ', '-').replace('&', '').replace(',', '').replace('--', '-')})")
    lines.append("\n---\n")

    global_counter = 1
    for cat in CATEGORIES:
        lines.append(f"\n## Category {cat['category_id']}: {cat['category_name']}\n")
        lines.append(f"*{cat['description']}*\n")
        
        for item in cat["ideas"]:
            lines.append(f"### {global_counter:04d}. {item['name']}")
            lines.append(f"- **Target Customer:** {item['customer']}")
            lines.append(f"- **Problem & Solution:** {item['problem_solution']}")
            lines.append(f"- **MVP Tech Stack & Build Time:** {item['mvp_stack']}")
            lines.append(f"- **High Customer Demand Driver:** {item['demand_driver']}")
            lines.append(f"- **Monetization & Pricing:** {item['monetization']}\n")
            global_counter += 1

    md_content = "\n".join(lines)
    with open(r"c:\Users\pedin\OneDrive\Documents\visiting card\1000_High_Demand_Startup_Ideas.md", "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"Successfully generated Markdown compendium with {global_counter - 1} ideas.")

def build_html_explorer():
    # Build clean interactive JSON dataset
    all_items = []
    counter = 1
    for cat in CATEGORIES:
        for item in cat["ideas"]:
            all_items.append({
                "global_id": counter,
                "cat_id": cat["category_id"],
                "cat_name": cat["category_name"],
                "name": item["name"],
                "customer": item["customer"],
                "problem_solution": item["problem_solution"],
                "mvp_stack": item["mvp_stack"],
                "demand_driver": item["demand_driver"],
                "monetization": item["monetization"]
            })
            counter += 1

    data_json = json.dumps(all_items)

    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>1,000 High-Demand Startup Ideas Explorer</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <style>
    body {{ font-family: 'Plus Jakarta Sans', sans-serif; }}
    .glass-card {{ background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px); }}
    .badge {{ font-size: 0.72rem; letter-spacing: 0.03em; }}
  </style>
</head>
<body class="bg-slate-950 text-slate-100 min-h-screen">
  <!-- Header -->
  <header class="border-b border-slate-800 bg-slate-900/80 sticky top-0 z-30 backdrop-blur-md">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
      <div class="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <div class="flex items-center gap-2">
            <span class="inline-flex items-center justify-center w-8 h-8 rounded-lg bg-emerald-500/20 text-emerald-400 font-bold text-sm">1K</span>
            <h1 class="text-xl font-extrabold tracking-tight text-white">Startup Ideas Explorer</h1>
            <span class="bg-indigo-500/20 text-indigo-300 text-xs px-2.5 py-0.5 rounded-full font-medium border border-indigo-500/30">1,000 High Demand</span>
          </div>
          <p class="text-xs text-slate-400 mt-1">10 Distinct Categories &bull; 100 Ideas Each &bull; Easy to Build &bull; High Demand &bull; Direct Monetization</p>
        </div>
        <div class="flex items-center gap-3">
          <div class="relative w-full md:w-80">
            <input type="text" id="searchInput" placeholder="Search keywords (e.g. Stripe, SMS, Next.js, Dental)..." 
              class="w-full bg-slate-800/90 border border-slate-700 rounded-xl px-4 py-2 text-sm text-white placeholder-slate-400 focus:outline-none focus:ring-2 focus:ring-emerald-500 focus:border-transparent transition-all">
          </div>
          <div class="text-xs font-semibold px-3 py-2 bg-slate-800 rounded-lg text-emerald-400 whitespace-nowrap border border-slate-700">
            Showing <span id="visibleCount">1000</span> / 1,000
          </div>
        </div>
      </div>

      <!-- Category Filter Pills -->
      <div class="flex items-center gap-1.5 overflow-x-auto py-3 no-scrollbar mt-2 border-t border-slate-800/60" id="categoryPills">
        <button onclick="setCategory(0)" class="cat-pill px-3 py-1 text-xs font-semibold rounded-lg transition-all whitespace-nowrap bg-emerald-500 text-slate-950 font-bold" data-cat="0">All Categories (1,000)</button>
        <button onclick="setCategory(1)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="1">1. AI Micro-SaaS (100)</button>
        <button onclick="setCategory(2)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="2">2. B2B Ops & Sales (100)</button>
        <button onclick="setCategory(3)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="3">3. E-Commerce & Retail (100)</button>
        <button onclick="setCategory(4)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="4">4. DevTools & DevOps (100)</button>
        <button onclick="setCategory(5)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="5">5. No-Code & Extensions (100)</button>
        <button onclick="setCategory(6)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="6">6. Local Business & SMB (100)</button>
        <button onclick="setCategory(7)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="7">7. Creator Economy (100)</button>
        <button onclick="setCategory(8)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="8">8. HR & Remote Work (100)</button>
        <button onclick="setCategory(9)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="9">9. FinTech & Taxes (100)</button>
        <button onclick="setCategory(10)" class="cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700" data-cat="10">10. Health & Wellness (100)</button>
      </div>
    </div>
  </header>

  <!-- Main Grid -->
  <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
    <div id="ideasContainer" class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
      <!-- Injected via JavaScript -->
    </div>
  </main>

  <script>
    const rawData = {data_json};
    let activeCat = 0;
    let searchFilter = "";

    const container = document.getElementById("ideasContainer");
    const countDisplay = document.getElementById("visibleCount");
    const searchInput = document.getElementById("searchInput");

    function renderCards() {{
      const filtered = rawData.filter(item => {{
        const matchesCat = activeCat === 0 || item.cat_id === activeCat;
        if (!matchesCat) return false;
        if (!searchFilter) return true;
        const text = `${{item.name}} ${{item.customer}} ${{item.problem_solution}} ${{item.mvp_stack}} ${{item.demand_driver}} ${{item.monetization}}`.toLowerCase();
        return text.includes(searchFilter);
      }});

      countDisplay.textContent = filtered.length;

      if (filtered.length === 0) {{
        container.innerHTML = `
          <div class="col-span-full py-16 text-center text-slate-400">
            <p class="text-lg font-semibold">No startup ideas matched your search.</p>
            <p class="text-xs text-slate-500 mt-1">Try searching for broader terms like "Stripe", "SMS", "AI", or "portal".</p>
          </div>
        `;
        return;
      }}

      container.innerHTML = filtered.map(item => `
        <div class="bg-slate-900 border border-slate-800 rounded-2xl p-5 hover:border-slate-700 hover:shadow-xl hover:shadow-emerald-500/5 transition-all flex flex-col justify-between group">
          <div>
            <div class="flex items-center justify-between gap-2 mb-2">
              <span class="text-xs font-mono font-bold text-slate-500">#${{String(item.global_id).padStart(4, '0')}}</span>
              <span class="badge px-2 py-0.5 rounded-md bg-slate-800 text-slate-300 font-semibold border border-slate-700">${{item.cat_name.split('&')[0].trim()}}</span>
            </div>
            <h3 class="text-base font-bold text-white group-hover:text-emerald-400 transition-colors mb-2 leading-snug">${{item.name}}</h3>
            
            <div class="mb-3">
              <span class="text-[11px] font-semibold uppercase tracking-wider text-slate-400 block mb-0.5">Target Audience</span>
              <p class="text-xs text-slate-300 leading-relaxed">${{item.customer}}</p>
            </div>

            <div class="mb-3 bg-slate-950/60 p-3 rounded-xl border border-slate-800/80">
              <span class="text-[11px] font-semibold uppercase tracking-wider text-emerald-400 block mb-1">Problem & Solution</span>
              <p class="text-xs text-slate-300 leading-relaxed">${{item.problem_solution}}</p>
            </div>

            <div class="mb-3">
              <span class="text-[11px] font-semibold uppercase tracking-wider text-indigo-400 block mb-0.5">Customer Demand Driver</span>
              <p class="text-xs text-slate-300 italic">"${{item.demand_driver}}"</p>
            </div>
          </div>

          <div class="pt-3 border-t border-slate-800/80 mt-2 space-y-2">
            <div class="flex items-start justify-between text-xs gap-2">
              <span class="text-slate-400 font-medium shrink-0">MVP Stack:</span>
              <span class="text-slate-200 text-right font-mono text-[11px]">${{item.mvp_stack}}</span>
            </div>
            <div class="flex items-center justify-between text-xs gap-2">
              <span class="text-slate-400 font-medium shrink-0">Monetization:</span>
              <span class="text-emerald-400 font-bold text-right">${{item.monetization}}</span>
            </div>
          </div>
        </div>
      `).join('');
    }}

    function setCategory(catId) {{
      activeCat = catId;
      document.querySelectorAll('.cat-pill').forEach(btn => {{
        const btnCat = parseInt(btn.getAttribute('data-cat'));
        if (btnCat === activeCat) {{
          btn.className = "cat-pill px-3 py-1 text-xs font-bold rounded-lg transition-all whitespace-nowrap bg-emerald-500 text-slate-950";
        }} else {{
          btn.className = "cat-pill px-3 py-1 text-xs font-medium rounded-lg transition-all whitespace-nowrap bg-slate-800 text-slate-300 hover:bg-slate-700";
        }}
      }});
      renderCards();
    }}

    searchInput.addEventListener('input', (e) => {{
      searchFilter = e.target.value.toLowerCase().trim();
      renderCards();
    }});

    // Initial render
    renderCards();
  </script>
</body>
</html>
"""
    with open(r"c:\Users\pedin\OneDrive\Documents\visiting card\startup_ideas_explorer.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    print("Successfully generated startup_ideas_explorer.html interactive dashboard.")

if __name__ == "__main__":
    print("Building full 1,000 startup ideas collection...")
    build_markdown()
    build_html_explorer()
    print("All builds completed successfully!")
