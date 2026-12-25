#!/usr/bin/env python3
"""Lightweight GEO/AI-search verification for the static UselessCN site."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]

checks = []
errors = []

def require(condition, message):
    checks.append(message)
    if not condition:
        errors.append(message)

llms = ROOT / "llms.txt"
require(llms.exists() and llms.stat().st_size > 800, "llms.txt exists and is substantial")
llms_text = llms.read_text(encoding="utf-8") if llms.exists() else ""
for phrase in [
    "UselessCN is an English-first portal",
    "Random website generator guide",
    "websites like The Useless Web",
    "pointless but fun",
]:
    require(phrase in llms_text, f"llms.txt contains: {phrase}")

random_page = (ROOT / "random-website-generator.html").read_text(encoding="utf-8")
for phrase in [
    "Random website generator FAQ",
    "How does the UselessCN random website generator work?",
    "What kind of websites can I discover here?",
    "FAQPage",
    "https://schema.org",
]:
    require(phrase in random_page, f"random page contains: {phrase}")

sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
require("https://uselesscn.cyou/random-website-generator.html" in sitemap, "sitemap includes random generator page")
require("<lastmod>" in sitemap, "sitemap includes lastmod values")

for path in ROOT.glob("*.html"):
    txt = path.read_text(encoding="utf-8", errors="ignore")
    require(not re.search(r"[\u4e00-\u9fff]", txt), f"no public Chinese residue in {path.name}")

sites = json.loads((ROOT / "data/sites.json").read_text(encoding="utf-8"))
require(len(sites) >= 30, "site pool has at least 30 entries")

for page in ["weird-browser-toys.html", "websites-to-waste-time.html", "random-fun-websites.html"]:
    page_text = (ROOT / page).read_text(encoding="utf-8")
    require("application/ld+json" in page_text, f"{page} has structured data")
    require("https://uselesscn.cyou/" + page in sitemap, f"sitemap includes {page}")

prank_page_path = ROOT / "funny-websites-to-prank-friends.html"
require(prank_page_path.exists(), "funny prank friends SEO page exists")
if prank_page_path.exists():
    prank_page = prank_page_path.read_text(encoding="utf-8")
    for phrase in [
        "Funny Websites to Prank Friends",
        "safe silly websites to send friends",
        "Quick safety checklist",
        "FAQPage",
        "Sponsor slot",
        "Random Generator",
    ]:
        require(phrase in prank_page, f"funny prank friends page contains: {phrase}")
    require("https://uselesscn.cyou/funny-websites-to-prank-friends.html" in sitemap, "sitemap includes funny prank friends page")
    require("Funny websites to prank friends" in llms_text, "llms.txt includes funny prank friends page")
    index_text = (ROOT / "index.html").read_text(encoding="utf-8")
    require("funny-websites-to-prank-friends.html" in index_text, "homepage links funny prank friends page")

ambient_page_path = ROOT / "ambient-visual-websites.html"
require(ambient_page_path.exists(), "ambient visual SEO page exists")
if ambient_page_path.exists():
    ambient_page = ambient_page_path.read_text(encoding="utf-8")
    for phrase in [
        "Ambient Visual Websites for Calm Browser Breaks",
        "Curated ambient visual examples",
        "Slow Roads",
        "Oimo Life",
        "FAQPage",
        "Random Generator",
    ]:
        require(phrase in ambient_page, f"ambient visual page contains: {phrase}")
    require("https://uselesscn.cyou/ambient-visual-websites.html" in sitemap, "sitemap includes ambient visual page")
    require("Ambient visual websites" in llms_text, "llms.txt includes ambient visual page")
    index_text = (ROOT / "index.html").read_text(encoding="utf-8")
    require("ambient-visual-websites.html" in index_text, "homepage links ambient visual page")

work_break_page_path = ROOT / "websites-for-short-breaks-at-work.html"
require(work_break_page_path.exists(), "short work breaks SEO page exists")
if work_break_page_path.exists():
    work_break_page = work_break_page_path.read_text(encoding="utf-8")
    for phrase in [
        "Websites for Short Breaks at Work",
        "quiet, low-risk browser breaks",
        "two-minute reset",
        "safe-for-work checklist",
        "Sponsor slot",
        "FAQPage",
        "Random Generator",
    ]:
        require(phrase in work_break_page, f"short work breaks page contains: {phrase}")
    require("https://uselesscn.cyou/websites-for-short-breaks-at-work.html" in sitemap, "sitemap includes short work breaks page")
    require("Websites for short breaks at work" in llms_text, "llms.txt includes short work breaks page")
    index_text = (ROOT / "index.html").read_text(encoding="utf-8")
    require("websites-for-short-breaks-at-work.html" in index_text, "homepage links short work breaks page")

playful_tool_page_path = ROOT / "playful-browser-tools.html"
require(playful_tool_page_path.exists(), "playful browser tools SEO page exists")
if playful_tool_page_path.exists():
    playful_tool_page = playful_tool_page_path.read_text(encoding="utf-8")
    for phrase in [
        "Playful Browser Tools for Tiny Creative Breaks",
        "zero-install creative tools",
        "micro tool selection checklist",
        "No download or account required",
        "Sponsor slot",
        "FAQPage",
        "Random Generator",
    ]:
        require(phrase in playful_tool_page, f"playful browser tools page contains: {phrase}")
    require("https://uselesscn.cyou/playful-browser-tools.html" in sitemap, "sitemap includes playful browser tools page")
    require("Playful browser tools" in llms_text, "llms.txt includes playful browser tools page")
    index_text = (ROOT / "index.html").read_text(encoding="utf-8")
    require("playful-browser-tools.html" in index_text, "homepage links playful browser tools page")

for new_site_id in ["slow-roads", "oimo-life", "google-gravity", "save-the-blocks"]:
    require(any(s.get("id") == new_site_id for s in sites), f"site pool includes {new_site_id}")

free_games_path = ROOT / "free-browser-games.html"
require(free_games_path.exists(), "free browser games SEO page exists")
if free_games_path.exists():
    free_games = free_games_path.read_text(encoding="utf-8")
    for phrase in [
        "Free Browser Games for Quick Breaks",
        "Curated free browser game picks",
        "Free browser games FAQ",
        "Cookie Clicker",
        "The Wiki Game",
        "Akinator",
        "Hextris",
        "Save the Blocks",
        "Sponsor slot",
        "FAQPage",
    ]:
        require(phrase in free_games, f"free browser games page contains: {phrase}")
    require("https://uselesscn.cyou/free-browser-games.html" in sitemap, "sitemap includes free browser games page")
    require("Free browser games for quick breaks" in llms_text, "llms.txt includes free browser games page")
    index_text = (ROOT / "index.html").read_text(encoding="utf-8")
    require("free-browser-games.html" in index_text, "homepage links free browser games page")
tiny_games_path = ROOT / "tiny-browser-games.html"
require(tiny_games_path.exists(), "tiny browser games SEO page exists")
if tiny_games_path.exists():
    tiny_games = tiny_games_path.read_text(encoding="utf-8")
    require("Save the Blocks" in tiny_games, "tiny browser games page includes Save the Blocks")
    require("https://puzzleblocktorture.com/save-the-blocks" in tiny_games, "tiny browser games page links to Save the Blocks")
require("https://uselesscn.cyou/advertise.html" in llms_text, "llms.txt includes sponsor review page")
robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
require("ai-input=yes" in robots and "ai-train=no" in robots, "robots declares AI search input allowed and AI training reserved")

index_text = (ROOT / "index.html").read_text(encoding="utf-8")
require(index_text.lower().count("<h2") >= 3, "homepage has at least three H2 section anchors")
for phrase in ["Useful references for the playful web culture", "https://theuselessweb.com/", "https://neal.fun/", "https://experiments.withgoogle.com/collection/chrome"]:
    require(phrase in index_text, f"homepage contextual references include: {phrase}")
robots_text = (ROOT / "robots.txt").read_text(encoding="utf-8")
require("Disallow: /" not in robots_text, "robots.txt does not block the whole site")
for bot in ["GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended", "CCBot"]:
    require(bot in robots_text, f"robots.txt has explicit AI crawler rule for {bot}")

# Monetization & AdSense verification
adsense_client = "ca-pub-5024490295948394"
html_files = list(ROOT.glob("*.html"))
require(len(html_files) >= 50, "at least 50 HTML files exist")
for h in html_files:
    c = h.read_text(encoding="utf-8")
    require(adsense_client in c, f"{h.name} contains Google AdSense client script tag")

affiliate_file = ROOT / "data/affiliate.json"
require(affiliate_file.exists(), "data/affiliate.json exists")
if affiliate_file.exists():
    aff_data = json.loads(affiliate_file.read_text(encoding="utf-8"))
    require("placement_slots" in aff_data and len(aff_data["placement_slots"]) >= 2, "affiliate.json defines placement slots")
    require("contact_email" in aff_data and aff_data["contact_email"] == "xie565699861@gmail.com", "affiliate.json defines contact email")

adv_html = (ROOT / "advertise.html").read_text(encoding="utf-8")
require("Monetization &amp; Partner Status" in adv_html, "advertise.html mentions monetization and partner status")
require("Starter Sponsor" in adv_html, "advertise.html defines starter sponsor")
require("Request a sponsor review" in adv_html, "advertise.html provides a sponsor-review CTA")
require("mailto:xie565699861@gmail.com?subject=UselessCN%20sponsor%20review" in adv_html, "advertise.html sponsor CTA uses the contact email")
require("What sponsors receive" in adv_html, "advertise.html explains sponsor deliverables")
require("editorial review" in adv_html.lower(), "advertise.html keeps editorial review language")
require("placement brief" in adv_html.lower(), "advertise.html provides a placement brief prompt")

if errors:
    print("GEO verification failed:")
    for e in errors:
        print("-", e)
    sys.exit(1)
print(f"GEO verification passed: {len(checks)} checks")
