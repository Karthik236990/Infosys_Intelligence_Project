"""Curated records for Infosys, collected through web research of public sources on 2026-12-05.

Every record carries a source key, so each fact can be traced and re-checked.
"""
COLLECTED_ON = "2026-12-05"

SOURCES = {
    "ceo": ("Infosys press release: CEO Designate (23 Jul 2026)", "https://www.infosys.com/newsroom/press-releases/2026/board-appoints-ceo-designate.html"),
    "lead": ("Integrated Annual Report 2025-26: leadership team", "https://www.infosys.com/investors/reports-filings/annual-report/annual/documents/2025-26/the-infosys-leadership-team.pdf"),
    "loc": ("Infosys Global Locations 2025-26", "https://www.infosys.com/investors/reports-filings/documents/global-presence2026.pdf"),
    "f20": ("Form 20-F for FY2026 (SEC)", "https://www.sec.gov/Archives/edgar/data/0001067491/000119312526270520/infy-20260331.htm"),
    "q2": ("Q2 FY27 financial statements, 30 Sep 2026 (SEC)", "https://www.sec.gov/Archives/edgar/data/1067491/000106749126000044/exv99w08.htm"),
    "fy26": ("FY26 consolidated financial statements (SEC)", "https://www.sec.gov/Archives/edgar/data/1067491/000106749126000018/exv99w10.htm"),
    "res": ("FY26 results press release (23 Apr 2026)", "https://tools.prnewswire.com/en-us/live/20823/release/20260423EN40867"),
    "hc": ("Outlook Business: Q4 FY26 results and headcount", "https://www.outlookbusiness.com/corporate/infosys-posts-28-qoq-jump-in-profit-to-8501-cr-in-q4-fy26"),
    "vc": ("Deccan Herald: Nitin Paranjpe named Vice-Chairman", "https://www.deccanherald.com/business/companies/infosys-names-nitin-paranjpe-as-non-executive-vice-chairman-3986960"),
    "founders": ("Infosys management profiles: founders", "https://infosys.com/about/management-profiles/founders.html"),
    "hist": ("History of Infosys (Bajaj Finserv)", "https://www.bajajfinserv.in/history-of-infosys"),
    "anth": ("Anthropic announcement (17 Feb 2026)", "https://anthropic.com/news/anthropic-infosys"),
    "oai": ("OpenAI collaboration release (22 Apr 2026)", "https://www.aap.com.au/aapreleases/cision20260422ae40827/"),
    "q4ex": ("Q4 FY26 earnings release exhibit (SEC)", "https://www.sec.gov/Archives/edgar/data/0001067491/000106749126000014/exv99w02.htm"),
}

# (name, designation, group, source)
PEOPLE = [
    ("Nandan M. Nilekani", "Co-founder and Chairman of the Board", "Board of Directors", "f20"),
    ("Nitin Paranjpe", "Independent Director and Vice-Chairman", "Board of Directors", "vc"),
    ("Salil Parekh", "Chief Executive Officer and Managing Director", "Board of Directors", "ceo"),
    ("D. Sundaram", "Independent Director", "Board of Directors", "f20"),
    ("Michael Gibbs", "Independent Director", "Board of Directors", "f20"),
    ("Bobby Parikh", "Independent Director", "Board of Directors", "f20"),
    ("Chitra Nayak", "Independent Director", "Board of Directors", "f20"),
    ("Govind Iyer", "Independent Director", "Board of Directors", "f20"),
    ("Helene Auriol Potier", "Independent Director", "Board of Directors", "f20"),
    ("Diane Enberg Jurgens", "Independent Director", "Board of Directors", "f20"),
    ("Ashiss Kumar Dash", "CEO Designate (to succeed as MD & CEO on 1 Apr 2027); EVP and Global Head", "Executive Committee", "ceo"),
    ("Jayesh Sanghrajka", "Chief Financial Officer", "Executive Committee", "lead"),
    ("Anand Swaminathan", "Segment Head - Communication, Media and Technology", "Executive Committee", "lead"),
    ("Arun Kumar H. R.", "Head - Business Strategy, Planning and Operations", "Executive Committee", "lead"),
    ("Dennis Kantilal Gada", "Segment Head - Banking and Financial Services", "Executive Committee", "lead"),
    ("Sumit Virmani", "Chief Marketing Officer", "Executive Committee", "lead"),
    ("Jasmeet Singh", "Segment Head - Manufacturing", "Executive Committee", "lead"),
    ("Shaji Mathew", "Chief Human Resources Officer", "Executive Committee", "lead"),
    ("Inderpreet Sawhney", "Chief Legal Officer and Chief Compliance Officer", "Executive Committee", "lead"),
    ("Satish H. C.", "Chief Delivery Officer", "Executive Committee", "lead"),
    ("Dinesh Rao", "Chief Delivery Officer", "Executive Committee", "lead"),
    ("Karmesh Gul Vaswani", "Segment Head - CPG, Logistics and Retail", "Executive Committee", "lead"),
    ("Mohammed Rafee Tarafdar", "Chief Technology Officer", "Other Senior Leaders", "lead"),
    ("Sandeep Mahindroo", "Financial Controller and Head - Investor Relations", "Other Senior Leaders", "lead"),
    ("N. R. Narayana Murthy", "Founder", "Founders", "founders"),
    ("S. Gopalakrishnan", "Co-founder", "Founders", "founders"),
    ("S. D. Shibulal", "Co-founder", "Founders", "founders"),
    ("K. Dinesh", "Co-founder", "Founders", "founders"),
    ("N. S. Raghavan", "Co-founder", "Founders", "founders"),
    ("Ashok Arora", "Co-founder", "Founders", "founders"),
]

# (city, country, region, type, latitude, longitude, source). Coordinates are approximate city centres.
_L = """Bengaluru|India|12.97|77.59;Mysuru|India|12.30|76.64;Mangaluru|India|12.91|74.86;Hubballi|India|15.36|75.12;Hyderabad|India|17.39|78.49;Chennai|India|13.08|80.27;Coimbatore|India|11.02|76.96;Pune|India|18.52|73.86;Mumbai|India|19.08|72.88;Nagpur|India|21.15|79.09;Indore|India|22.72|75.86;Ahmedabad|India|23.02|72.57;Gurugram|India|28.46|77.03;Noida|India|28.54|77.39;Chandigarh|India|30.73|76.78;Mohali|India|30.70|76.72;Jaipur|India|26.91|75.79;Kolkata|India|22.57|88.36;Bhubaneswar|India|20.30|85.82;Guwahati|India|26.14|91.74;Visakhapatnam|India|17.69|83.22;Thiruvananthapuram|India|8.52|76.94;Kochi|India|9.93|76.27
New York|United States|40.71|-74.01;Atlanta|United States|33.75|-84.39;Austin|United States|30.27|-97.74;Houston|United States|29.76|-95.37;Richardson|United States|32.95|-96.73;Raleigh|United States|35.78|-78.64;Charlotte|United States|35.23|-80.84;Hartford|United States|41.77|-72.67;Providence|United States|41.82|-71.41;Indianapolis|United States|39.77|-86.16;Bellevue|United States|47.61|-122.20;San Ramon|United States|37.78|-121.98;Santa Clara|United States|37.35|-121.95;Tempe|United States|33.43|-111.94;Milwaukee|United States|43.04|-87.91
Toronto (Mississauga)|Canada|43.59|-79.64;Calgary|Canada|51.04|-114.07;Vancouver|Canada|49.28|-123.12;Ottawa|Canada|45.42|-75.70;Mexico City|Mexico|19.43|-99.13;Monterrey|Mexico|25.69|-100.32;Guadalajara|Mexico|20.66|-103.35;Sao Paulo|Brazil|-23.55|-46.63;Rio de Janeiro|Brazil|-22.91|-43.17;Buenos Aires|Argentina|-34.60|-58.38;Santiago|Chile|-33.45|-70.67;Lima|Peru|-12.05|-77.04;San Jose|Costa Rica|9.93|-84.08;Aguadilla|Puerto Rico|18.43|-67.15
London|United Kingdom|51.51|-0.13;Edinburgh|United Kingdom|55.95|-3.19;Frankfurt|Germany|50.11|8.68;Berlin|Germany|52.52|13.41;Munich|Germany|48.14|11.58;Stuttgart|Germany|48.78|9.18;Paris|France|48.86|2.35;Amsterdam|Netherlands|52.37|4.90;Brussels|Belgium|50.85|4.35;Zurich|Switzerland|47.38|8.54;Vienna|Austria|48.21|16.37;Dublin|Ireland|53.35|-6.26;Milan|Italy|45.46|9.19;Madrid|Spain|40.42|-3.70;Lisbon|Portugal|38.72|-9.14;Stockholm|Sweden|59.33|18.07;Oslo|Norway|59.91|10.75;Copenhagen|Denmark|55.68|12.57;Espoo|Finland|60.21|24.66;Warsaw|Poland|52.23|21.01;Lodz|Poland|51.76|19.46;Prague|Czech Republic|50.08|14.44;Brno|Czech Republic|49.20|16.61;Budapest|Hungary|47.50|19.04;Bucharest|Romania|44.43|26.10;Sofia|Bulgaria|42.70|23.32;Belgrade|Serbia|44.79|20.45;Istanbul|Turkey|41.01|28.98
Dubai|United Arab Emirates|25.20|55.27;Riyadh|Saudi Arabia|24.71|46.68;Doha|Qatar|25.29|51.53;Muscat|Oman|23.59|58.41;Hod Hasharon|Israel|32.15|34.89;Johannesburg|South Africa|-26.20|28.05;Reduit|Mauritius|-20.23|57.50
Sydney|Australia|-33.87|151.21;Melbourne|Australia|-37.81|144.96;Brisbane|Australia|-27.47|153.03;Perth|Australia|-31.95|115.86;Canberra|Australia|-35.28|149.13;Auckland|New Zealand|-36.85|174.76;Singapore|Singapore|1.35|103.82;Petaling Jaya|Malaysia|3.11|101.61;Manila|Philippines|14.60|120.98;Bangkok|Thailand|13.76|100.50;Tokyo|Japan|35.68|139.69;Osaka|Japan|34.69|135.50;Shanghai|China|31.23|121.47;Beijing|China|39.90|116.41;Shenzhen|China|22.54|114.06;Hangzhou|China|30.27|120.16;Hong Kong|Hong Kong|22.32|114.17;Taipei|Taiwan|25.03|121.57;Seoul|South Korea|37.57|126.98;Yerevan|Armenia|40.18|44.51"""
_REGION = {"India": "India", "United States": "North America", "Canada": "North America", "Mexico": "North America",
           "Puerto Rico": "North America", "Costa Rica": "Latin America", "Brazil": "Latin America",
           "Argentina": "Latin America", "Chile": "Latin America", "Peru": "Latin America",
           "United Arab Emirates": "Middle East & Africa", "Saudi Arabia": "Middle East & Africa",
           "Qatar": "Middle East & Africa", "Oman": "Middle East & Africa", "Israel": "Middle East & Africa",
           "South Africa": "Middle East & Africa", "Mauritius": "Middle East & Africa"}
_APAC = {"Australia", "New Zealand", "Singapore", "Malaysia", "Philippines", "Thailand", "Japan", "China",
         "Hong Kong", "Taiwan", "South Korea", "Armenia"}
LOCATIONS = []
for item in _L.replace("\n", ";").split(";"):
    city, country, lat, lon = item.split("|")
    region = _REGION.get(country, "Asia Pacific" if country in _APAC else "Europe")
    kind = "Headquarters" if city == "Bengaluru" else "Office / development centre"
    LOCATIONS.append((city, country, region, kind, float(lat), float(lon), "loc"))

# (name, relationship, country, focus, year, value, source)
ENTITIES = [
    ("Infosys BPM", "Subsidiary", "India", "Business process management", "", "", "ceo"),
    ("EdgeVerve Systems", "Subsidiary", "India", "Software platforms, including Finacle", "", "", "ceo"),
    ("Infosys Consulting", "Subsidiary", "Switzerland", "Management consulting", "", "", "ceo"),
    ("Infosys Public Services", "Subsidiary", "United States", "Public sector services, North America", "", "", "ceo"),
    ("Infosys McCamish Systems", "Subsidiary", "United States", "Listed under Infosys BPM", "", "", "loc"),
    ("Panaya", "Subsidiary", "United States", "Software platform", "", "", "loc"),
    ("Stater N.V.", "Subsidiary", "Netherlands", "Part of the Infosys group", "", "", "loc"),
    ("WongDoody", "Subsidiary", "United States", "Experience and design business", "", "", "loc"),
    ("BASE life science", "Subsidiary", "Denmark", "Life sciences consulting", "", "", "loc"),
    ("Fluido", "Subsidiary", "Finland", "Part of the Infosys group", "", "", "loc"),
    ("GuideVision", "Subsidiary", "Czech Republic", "Part of the Infosys group", "", "", "loc"),
    ("in-tech", "Subsidiary", "Germany", "Automotive engineering", "", "", "loc"),
    ("InSemi Technology Services", "Subsidiary", "India", "Part of the Infosys group", "", "", "loc"),
    ("MRE Consulting", "Acquisition", "United States", "Energy trading and risk management consulting", "2025", "INR 813 crore total for MRE and The Missing Link", "fy26"),
    ("The Missing Link", "Acquisition", "Australia", "Cybersecurity services", "2025", "INR 813 crore total for MRE and The Missing Link", "fy26"),
    ("Stratus Global", "Acquisition", "United States", "Technology for property and casualty insurers", "2026", "INR 701 crore (provisional)", "q2"),
    ("Optimum Healthcare IT", "Acquisition", "United States", "Healthcare digital transformation", "2026", "USD 365 million including earn-outs", "q2"),
    ("Anthropic", "Partner", "United States", "Claude models and Claude Code with Infosys Topaz", "2026", "", "anth"),
    ("OpenAI", "Partner", "United States", "Codex with Infosys Topaz Fabric", "2026", "", "oai"),
    ("Cognition", "Partner", "United States", "Agentic AI engineering (Devin)", "2026", "", "q4ex"),
]
# Optimum value comes from the Q1 FY27 results exhibit.
SOURCES["q1"] = ("Q1 FY27 results exhibit (SEC)", "https://www.sec.gov/Archives/edgar/data/0001067491/000106749126000034/exv99w03.htm")
ENTITIES = [e[:-1] + ("q1",) if e[0] == "Optimum Healthcare IT" else e for e in ENTITIES]

OVERVIEW = [
    ("Legal name", "Infosys Limited", "q2"),
    ("Industry", "IT services and consulting (AI-first business consulting and technology services)", "q2"),
    ("Founded", "1981, Pune", "hist"),
    ("Headquarters / registered office", "Electronics City, Hosur Road, Bengaluru 560100, Karnataka, India", "q2"),
    ("Stock listings", "BSE, NSE, NYSE (ADS). Ticker: INFY", "q2"),
    ("Employees", "328,594 as of 31 March 2026", "hc"),
    ("Global presence", "290 locations in 59 countries as of 31 March 2026", "loc"),
    ("FY26 revenue", "USD 20,158 million (INR 1,78,650 crore)", "res"),
    ("Website", "https://www.infosys.com", "ceo"),
]

# INR crore, consolidated, year ended 31 March
FINANCIALS = [
    ("FY2025", "Revenue from operations", 162990), ("FY2026", "Revenue from operations", 178650),
    ("FY2025", "Profit for the year", 26750), ("FY2026", "Profit for the year", 29474),
]


# ---- Enrichment: products, social links, profiles, summaries, investors, gaps ----
SOURCES["share"] = ("Arthneeti: Infosys shareholding, Sep 2026", "https://www.arthneeti.com/stocks/infosys-ltd/shareholding")

# (category, offering)  from the site navigation on the CEO press release page
SERVICES = [(cat, name) for cat, names in {
    "AI and data": "Infosys Topaz,Applied AI,Generative AI",
    "Cloud and infrastructure": "Infosys Cobalt (cloud),Infrastructure services,Network transformation",
    "Engineering": "Engineering services,Internet of Things,Application modernization",
    "Enterprise applications": "SAP,Oracle,Salesforce,Microsoft business applications",
    "Assurance and security": "Cyber security,Quality engineering",
    "Consulting and operations": "Consulting,Business process management,Application development and maintenance",
    "Experience": "Infosys Aster,Digital marketing,Digital commerce",
    "Platforms": "EdgeVerve,Finacle,Infosys Equinox,Topaz Fabric,Wingspan,Helix,Panaya",
}.items() for name in names.split(",")]

INDUSTRIES = ("Aerospace & Defense,Agriculture,Automotive,Chemical Manufacturing,Communication Services,"
    "Consumer Packaged Goods,Education,Engineering Procurement & Construction,Financial Services,Healthcare,"
    "High Technology,Industrial Manufacturing,Information Services & Publishing,Insurance,Life Sciences,"
    "Logistics & Distribution,Media & Entertainment,Mining,Oil & Gas,Private Equity,Professional Services,"
    "Public Sector,Retail,Semiconductor,Travel & Hospitality,Utilities,Waste Management").split(",")

SOCIAL = [("Website", "https://www.infosys.com"), ("LinkedIn", "https://www.linkedin.com/company/infosys"),
    ("X", "https://www.x.com/infosys"), ("Facebook", "https://www.facebook.com/Infosys"),
    ("YouTube", "https://www.youtube.com/user/Infosys")]

# Only profile URLs actually seen during research. Others get a search link in the website.
PROFILES = {
    "Salil Parekh": "https://www.infosys.com/about/management-profiles/salil-parekh.html",
    "N. R. Narayana Murthy": "https://www.infosys.com/about/management-profiles/narayana-murthy.html",
    "Jayesh Sanghrajka": "https://www.infosys.com/about/management-profiles/jayesh-sanghrajka.html",
    "Shaji Mathew": "https://www.infosys.com/about/management-profiles/shaji-mathew.html",
    "Inderpreet Sawhney": "https://www.infosys.com/about/management-profiles/inderpreet-sawhney.html",
    "Mohammed Rafee Tarafdar": "https://www.infosys.com/iki/about/mohammed-rafee-tarafdar.html",
}

# AI-written (Claude) summaries, restricted to facts found in the sources.
SUMMARIES = {
    "Nandan M. Nilekani": "Co-founder of Infosys and Chairman of the Board.",
    "Salil Parekh": "CEO and MD since January 2018. Engineering graduate of IIT Bombay with a master's from Cornell; earlier on the group executive board of his previous employer. His term ends on 31 March 2027.",
    "Ashiss Kumar Dash": "CEO Designate with over three decades at Infosys. Alumnus of IIT Kharagpur; scheduled to become MD and CEO on 1 April 2027, subject to the announced transition and shareholder approval of the appointment.",
    "Jayesh Sanghrajka": "Group Chief Financial Officer since April 2024; previously Deputy CFO.",
    "Mohammed Rafee Tarafdar": "Chief Technology Officer. Mechanical engineering degree; founded the Strategic Technology Group and co-authored The Live Enterprise.",
    "Shaji Mathew": "Chief Human Resources Officer with over 33 years at Infosys across delivery, client and people management. Studied at NIT Calicut.",
    "Inderpreet Sawhney": "Chief Legal Officer and Chief Compliance Officer, leading the legal and compliance function.",
    "Diane Enberg Jurgens": "Independent Director from April 2026. Holds an MBA from Seattle University and a master's in electrical engineering from the University of Washington.",
    "Nitin Paranjpe": "Appointed Vice-Chairman in April 2026; brings board experience at Hindustan Unilever and Heineken.",
    "N. R. Narayana Murthy": "Founder of Infosys (1981) and its chief executive until March 2002.",
}

ENTITIES.append(("Versent Group", "Announced acquisition", "Australia", "Digital transformation; 75% stake agreed in Aug 2025", "2025", "Up to AUD 233 million", "fy26"))

SHAREHOLDING = [("Domestic institutions", 42.66), ("Foreign institutions", 27.44), ("Public", 15.59),
    ("Promoters", 13.90), ("Others", 0.21), ("Government", 0.20)]

GAPS = [
    "No group-level Chief Operating Officer appears in the 2025-26 leadership list (the COO listed there belongs to Infosys BPM).",
    "Verified personal LinkedIn URLs were not collected; the site offers a LinkedIn search link instead.",
    "Official profile pages were captured for only some executives.",
    "Named major investors are not listed; only shareholding by category (a third-party source).",
    "The subsidiary list is a selection, not the full legal group structure.",
    "Locations are a city-level selection; coordinates are approximate.",
    "Executive Committee list is as published for 2025-26 and may have changed since.",
]
COMPANY_SUMMARY = ("Infosys is a Bengaluru-headquartered IT services and consulting company founded in Pune in 1981. "
    "It crossed USD 20 billion in revenue in FY26, employed 328,594 people at 31 March 2026 and is repositioning "
    "around AI-first services, with 2026 collaborations including Anthropic, OpenAI and Cognition. "
    "A CEO transition from Salil Parekh to Ashiss Kumar Dash is scheduled for 1 April 2027.")

# Background sources used for executive summaries
SOURCES.update({
    "bg_parekh": ("Wikipedia: Salil Parekh", "https://en.wikipedia.org/wiki/Salil_Parekh"),
    "bg_cfo": ("GlobalData: Infosys executives", "https://www.globaldata.com/company-profile/infosys-limited-financial-services-group/executives/"),
    "bg_cto": ("Forbes India: Rafee Tarafdar", "https://www.forbesindia.com/article/ai-special-2025/rafee-tarafdar-transforming-infosys-into-aifirst-company/96219/1"),
    "bg_jurgens": ("NSE filing: director appointment", "https://nsearchives.nseindia.com/corporate/INFY_18042026093806_SE_Filing18042026.pdf"),
    "bg_ceos": ("Business2Community: Infosys history and CEOs", "https://business2community.com/statistics-pages/history-of-infosys"),
    "bg_nav": ("Infosys WEF profile: Rafee Tarafdar", "https://www.infosys.com/wef/2025/rafee-tarafdar.html"),
})
