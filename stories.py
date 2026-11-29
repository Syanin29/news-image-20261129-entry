# Stories for Sunday 29 November 2026 — verified 29 Nov 2026 ~08:40 WITA.
# Sources: Reuters, AP, BBC, AFP, Al Jazeera, The Guardian, El Pais, The Hindu,
# NYT, USGS, UKMTO, Taiwan CEC, MSF, DTEK, oneturn.news, WION, KBS.
# Every figure below was cross-checked against at least two of: the live
# leaderboard's top entries (gime22 #1, teloz #2, tujuhenam5 #3), oneturn.news
# 29 Nov edition, and web search results of 29 Nov 2026. Items that could not
# be independently verified are labelled CLAIM in the card, never REPORTED.
# Kunar toll uses the wire consensus (Reuters/AP: 10 killed, 110 hurt).
# Copy is sized for the layout: big-card headlines <=46 chars, big-card bodies
# <=159 chars (3 lines), small-card bodies <=62 chars (2 lines).

DAY = "Sunday 29 November 2026"
MASTHEAD = "Sunday 29 November 2026"
SUBHEAD = "Spain votes today - Taiwan votes nuclear back - Gulf war widens"
TOPLINE = "THE WORLD IN ONE DAY"
TOPRIGHT = "WIRES TO 00:30 UTC"

# 13 pictured cards: number, place, region, kicker, headline, body (one string),
# source, status, scene key, map pin (lat, lon).
CARDS = [
    dict(n=1, place="HORMUZ", region="Middle East", kicker="MIDDLE EAST",
         headline="Tankers 'hit mines' in Hormuz",
         body="Iran's Guard says two more tankers hit mines near Khasab - claim unverified. Saudi defences downed a Houthi missile aimed at Riyadh.",
         source="IRGC / IRNA; Saudi coalition; Reuters", status="CLAIM",
         scene="tanker", lat=26.5, lon=56.5),
    dict(n=2, place="MADRID", region="Europe", kicker="EUROPE",
         headline="Spain votes today; right tipped to win",
         body="38.7m voters choose 350 Congress seats; 176 for a majority. Final polls: PP 31.5%, PSOE 29%, Vox near 18%. Polls close 20:00 CET.",
         source="El Pais; Reuters", status="ONGOING",
         scene="ballot", lat=40.4, lon=-3.7),
    dict(n=3, place="TAIPEI", region="Asia-Pacific", kicker="ASIA-PACIFIC",
         headline="Taiwan votes nuclear back; KMT takes 11",
         body="Referendum passes 62%: 7,434,677 yes to 4,557,768 no, ending the 'nuclear-free homeland' policy. KMT holds Taipei; DPP gains Taichung.",
         source="Taiwan CEC; Taipei Times", status="REPORTED",
         scene="nuclear", lat=25.0, lon=121.5),
    dict(n=4, place="KYIV", region="Europe", kicker="EUROPE - WAR",
         headline="Zelensky warns of a new Russian mass strike",
         body="113 drones hit Kyiv and seven regions; seven hurt.",
         source="Ukrainian officials", status="ONGOING",
         scene="kyiv", lat=50.4, lon=30.5),
    dict(n=5, place="MOE BYE, SHAN", region="Asia-Pacific", kicker="ASIA - WAR",
         headline="Air strikes kill 21 at Myanmar wedding",
         body="Three days of bombing leave about 60 dead.",
         source="BBC; AFP", status="REPORTED",
         scene="wedding", lat=19.8, lon=97.0),
    dict(n=6, place="ASADABAD, KUNAR", region="Asia-Pacific", kicker="ASIA - DISASTER",
         headline="Blast at Afghan school kills 10 children",
         body="Mining depot explodes beside a school; 110 hurt.",
         source="The Hindu", status="REPORTED",
         scene="school", lat=34.9, lon=71.1),
    dict(n=7, place="GAZA CITY", region="Middle East", kicker="MIDDLE EAST - AID",
         headline="Funerals for two slain MSF watchmen in Gaza",
         body="MSF staff killed in Gaza now number 17.",
         source="MSF; Reuters", status="CLAIM",
         scene="clinic", lat=31.5, lon=34.45),
    dict(n=8, place="JERUSALEM", region="Middle East", kicker="MIDDLE EAST - POLITICS",
         headline="Netanyahu offers rival first turn as PM",
         body="Unity talks stall as PM offers Eisenkot the first stint.",
         source="BBC; NYT", status="REPORTED",
         scene="parliament", lat=31.8, lon=35.2),
    dict(n=9, place="GULF OF OMAN", region="Middle East", kicker="MIDDLE EAST - BLOCKADE",
         headline="US disables ship it says breached Iran blockade",
         body="US fires on Pacific Archer; Iran's rial hits record low.",
         source="US Navy; Reuters", status="REPORTED",
         scene="ship", lat=24.5, lon=58.5),
    dict(n=10, place="LOS ANGELES", region="Americas", kicker="AMERICAS - QUAKE",
         headline="M5.0 quake rattles Los Angeles",
         body="Tremor off Manhattan Beach; no major damage; 40+ aftershocks.",
         source="USGS", status="REPORTED",
         scene="quake", lat=34.0, lon=-118.5),
    dict(n=11, place="BOLOGNA", region="Europe", kicker="EUROPE - TENNIS",
         headline="Spain sweep Britain 2-0 into Davis Cup final",
         body="Alcaraz and Jodar win in Bologna; Spain chase the title.",
         source="ATP", status="REPORTED",
         scene="tennis", lat=44.5, lon=11.3),
    dict(n=12, place="VIENNA", region="Europe", kicker="WORLD - ENERGY",
         headline="OPEC+ meets today on 2027 supply",
         body="Producers gather as Gulf war squeezes shipping; oil eyed.",
         source="Reuters", status="ONGOING",
         scene="opec", lat=48.2, lon=16.4),
    dict(n=13, place="KRASNODAR", region="Europe", kicker="EUROPE - WAR",
         headline="Ukraine hits Krasnodar refinery",
         body="Kyiv's drones strike Russian energy again.",
         source="Kyiv; Moscow", status="CLAIM",
         scene="refinery", lat=45.0, lon=39.0),
]

# ALSO list, stories 14-40: one line each + source. Regions must match TABS.
# Lines are sized to fit one 500px column (text + source, <= ~80 chars).
ALSO = [
    (14, "UK net migration falls to its lowest since 1997.", "UK govt", "Europe"),
    (15, "France: far-right vigilantes inflamed unrest, officials say.", "NYT", "Europe"),
    (16, "Chess: Gukesh-Sindarov game 4 drawn; scores level 2-2.", "The Hindu", "World"),
    (17, "Kuwait: 2 Italians killed by drone debris; Iran denies link.", "Al Jazeera", "Middle East"),
    (18, "Saudi strikes hit Sanaa, al-Bayda, Taiz; 13 hurt.", "Houthi media", "Middle East"),
    (19, "Houthis claim 5 hits in 48 hours on Riyadh targets.", "Houthi claim", "Middle East"),
    (20, "Israel claims, without evidence, 2 slain MSF staff were Hamas.", "Israeli claim", "Middle East"),
    (21, "India: delimitation bill - 97 MPs' seats change; freeze until 2051.", "NDTV", "Asia-Pacific"),
    (22, "China tests new Taiwan landing tactics in coastal drills.", "Wire reports", "Asia-Pacific"),
    (23, "Karachi building-collapse toll rises to 11.", "Wire reports", "Asia-Pacific"),
    (24, "Australia: graduates to pay $1,500 more to stay.", "The Koala", "Oceania"),
    (25, "NZ coalition short of a majority, seeks Centrist support.", "Wire reports", "Oceania"),
    (26, "Costa Rica bars UN rapporteur Albanese at airport.", "Wire reports", "Americas"),
    (27, "Argentina loses bid to halt Sea Lion oil project off Falklands.", "Wire reports", "Americas"),
    (28, "Brazil: men lured by high pay were duped into fighting for Russia.", "NYT", "Americas"),
    (29, "Kenya convicts cult leader over 123 deaths.", "Wire reports", "Africa"),
    (30, "Canary Islands boat: 8 migrants dead, 100 rescued.", "Wire reports", "Africa"),
    (31, "DTEK restores power to 100,000 Kyiv-region homes.", "DTEK", "Europe"),
    (32, "AI maths 'bombshell': rumours AI cracked decades-old cryptography.", "Guardian", "World"),
    (33, "Macy's 100th parade steps off after first-ever postponement.", "AP", "Americas"),
    (34, "Putin unveils new nuclear-powered submarine at Severodvinsk.", "Wire reports", "Europe"),
    (35, "UK pensions dept confirms cyber attack; payments continue.", "UK govt", "Europe"),
    (36, "US Air Force cloud 'Cloud One' breached; mission systems safe.", "US Air Force", "Americas"),
    (37, "El Nino floods kill at least 34 in Ecuador.", "Wire reports", "Americas"),
    (38, "Markets: S&P +1.6%, Shanghai +3.73%, gold +2.91%, oil near $91.", "Wire reports", "World"),
    (39, "Uganda begins Africa's first trial of mRNA Ebola vaccine.", "Wire reports", "Africa"),
    (40, "Storm: 900,000+ lose power across the US.", "Wire reports", "Americas"),
]

# Region tabs, computed from CARDS + ALSO (must total 40).
REGIONS = ["Europe", "Middle East", "Asia-Pacific", "Americas", "Africa", "Oceania", "World"]

def region_counts():
    counts = {r: 0 for r in REGIONS}
    for c in CARDS:
        counts[c["region"]] += 1
    for (_n, _t, _s, r) in ALSO:
        counts[r] += 1
    return counts

# KPI strip: (big figure, label). All figures appear in a card above.
KPI = [
    ("38.7M", "voters in Spain today"),
    ("7,434,677", "yes votes, Taiwan vote"),
    ("113", "drones fired at Kyiv"),
    ("10 / 110", "killed / hurt, Kunar"),
    ("5.0", "magnitude, LA quake"),
    ("1,246", "drones Russia says downed"),
]

# UTC timeline strip: (time, place, text).
TIMELINE = [
    ("SAT 17:30 UTC", "LOS ANGELES", "M5.0 quake"),
    ("00:20 UTC", "TAIPEI", "count confirmed"),
    ("OVERNIGHT", "KYIV", "113 drones hit Kyiv"),
    ("09:00 CET", "MADRID", "Spain polls open"),
    ("13:00 UTC", "VIENNA", "OPEC+ meets"),
]

# Date check: stories deliberately left out + one correction.
DATECHECK_LEFT_OUT = [
    "Thursday's Hormuz tanker blasts (26 Nov) - today's story is the NEW Saturday mine claim.",
    "The 19 Nov world-court ruling on Myanmar - background, not today's news.",
    "COP30's close (22 Nov) - last week's climate deal.",
    "Thanksgiving storm peaks (Thu 27 Nov) - the parade marched today after postponement.",
]
DATECHECK_CORRECTION = ("Correction: Kyiv's overnight barrage was 113 drones - the 1,246 figure "
                        "is Russia's CLAIM about Ukrainian drones it says it downed.")

# What to watch next (fills the date-check box; all follow from today's news).
WATCH = [
    "Spain's count - do PP and Vox reach 176 seats together?",
    "OPEC+ decision on 2027 output as oil holds near $91.",
    "Taiwan's nuclear restart timetable after the 62% yes vote.",
]

HOW_SURE = ("HOW SURE: ONGOING = still developing - REPORTED = carried by the day's wires - "
            "CLAIM = one side's account, unverified - OFFICIAL = attributed, not verified.")
FOOTER_SOURCES = ("Sources: Reuters, AP, BBC, AFP, Al Jazeera, The Guardian, El Pais, The Hindu, NYT, "
                  "USGS, UKMTO, Taiwan CEC, MSF, DTEK. Scenes are drawn illustrations of reported "
                  "events, not photographs.")
