import os

NAV = [
    ("Home", "index.html", None),
    ("About", "pages/about.html", [
        ("SRIET About", "pages/about-sriet.html"),
        ("Conference", "pages/about-conference.html"),
        ("Department of Civil Engineering", "pages/department-civil.html"),
        
    ]),
    ("Conference", "pages/call-for-paper.html", [
        ("Ethics Statement", "pages/ethics.html"),
        ("Call for Paper", "pages/call-for-paper.html"),
        ("Committee", "pages/committee.html"),
        ("Keynote Speakers", "pages/keynote-speakers.html"),
        ("Peer Review Policy", "pages/peer-review.html"),
        ("Important Dates", "pages/important-dates.html"),
        ("Venue", "pages/venue.html"),
        ("Acknowledgment", "pages/acknowledgment.html"),
        ("Places to Visit", "pages/places-to-visit.html"),
    ]),
    ("Submission", "pages/submission.html", None),
    ("Publication", "pages/publication.html", None),
    ("Registration", "pages/registration.html", None),
    ("Contact", "pages/contact.html", None),
]

MAP_URL = "https://maps.app.goo.gl/4YttgimQ5gUBbNv57"

SIDE = [
    ("About", ["about-conference", "department-civil", "about-sriet"]),
    ("Conference", ["ethics", "call-for-paper", "committee", "keynote-speakers", "peer-review", "important-dates", "venue", "acknowledgment", "places-to-visit"]),
]

DATES = [
    ("Abstract submission", "15 January 2027"),
    ("Notification of acceptance", "10 February 2027"),
    ("Full paper submission", "20 February 2027"),
    ("Camera-ready paper", "10 March 2027"),
    ("Early registration closes", "15 March 2027"),
    ("Conference days", "19–20 February 2027"),
]

COMMITTEE = [
    ("Chief Patrons", [
        ("Dr. Madan A Sendhil", "Chairman", "madan-sendhil.jpg"),
        ("Prof. S. Shanmugam", "Managing Trustee", "shanmugam.jpg"),
    ]),
    ("Patrons", [
        ("Dr. H. Ganesan", "Principal, SRIET", "ganesan.jpg"),
        ("Dr. R. Thenmozhi", "Academic Advisor, SRIET", "thenmozhi.jpg"),
    ]),
    ("Convenor", [
        ("Dr. A. Suresh Kumar", "Prof &amp; Head CIVIL, Sri Ranganathar Institute of Engineering and Technology", "suresh-kumar.jpg"),
    ]),
    ("Organizing Chair", [
        ("Mr. K. Vijay Sankar", "AP/Civil, SRIET", "vijay-sankar.jpg"),
        ("Mr. S. Pream Kumar", "AP/Civil, SRIET", "pream-kumar.jpg"),
    ]),
    ("Secretary's", [
        ("Mrs. U. Nandhini", "AP/Civil, SRIET", "nandhini.jpg"),
        ("Mrs. M. P. Meera", "AP/Civil, SRIET", "meera.jpg"),
    ]),
    ("Coordinators", [
        ("Mrs. M. Priyanka", "AP/Civil, SRIET", "priyanka.jpg"),
        ("Mr. K. Aswin Kumar", "AP/Civil, SRIET", "aswin-kumar.jpg"),
        ("Mrs. A. Srinisha", "AP/Civil, SRIET", "srinisha.jpg"),
    ]),
]

THEMES = [
    ("Material Science", "Design for floods, quakes and ageing assets."),
    ("Renewable Energy", "Advanced materials, analysis and retrofitting."),
    ("Sustainable Environment", "Foundations, ground improvement, slope stability."),
    ("Multi-disciplinary Innovations", "Hydrology, urban drainage and water quality."),
]


def lab(p):
    return p.split("/")[-1][:-5]


def title(s):
    return {
        "ethics": "Ethics Statement",
        "call-for-paper": "Call for Paper",
        "peer-review": "Peer Review Policy",
        "about-conference": "About the Conference",
        "department-civil": "Department of Civil Engineering",
        "about-sriet": "SRIET About",
        "places-to-visit": "Places to Visit",
        "keynote-speakers": "Keynote Speakers",
    }.get(s, s.replace("-", " ").title())


def head(root, t, home=False, active_slug="index"):
    chev = '<svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
    nav = ""
    for n, p, sub in NAV:
        d = '<ul class="dd">' + "".join(f'<li><a href="{root}{sp}">{sn}</a></li>' for sn, sp in sub) + "</ul>" if sub else ""
        is_active = (active_slug == "index" and p == "index.html") or (p.endswith(f"/{active_slug}.html")) or (sub and any(sp.endswith(f"/{active_slug}.html") for _, sp in sub))
        cls_a = ' class="active"' if is_active else ""
        icon = chev if sub else ""
        nav += f'<li class="{"has-dd" if sub else ""}"><a href="{root}{p}"{cls_a}>{n}{icon}</a>{d}</li>'

    logo_err = "this.parentElement.classList.add('is-empty');this.remove()"
    css = "".join(
        f'<link rel="stylesheet" href="{root}css/{c}.css">'
        for c in ["style", "header", "homepage" if home else "pages", "footer", "responsive"]
    )
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} | ICIEEM 2027</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:wght@500;600;700&family=Inter:wght@400;500&family=Plus+Jakarta+Sans:wght@500;600;700&family=Source+Sans+3:wght@400;600;700&display=swap">
{css}</head><body>
<div class="topbar"><div class="wrap">
<span class="topbar-notice"><span class="topbar-dot" aria-hidden="true"></span><span><b>Call for papers is open.</b> Abstracts due 15 January 2027</span></span>
<span class="topbar-links">
<a href="mailto:icieem@gmail.com"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>icieem@gmail.com</a>
<a href="tel:+919842232948"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 006 6L16 14l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></svg>9842232948</a>
<a href="tel:+919944334638">9944334638</a>
</span></div></div>
<header class="site-header"><div class="wrap bar">
<a class="brand" href="{root}index.html" aria-label="SRIET ICIEEM 2027 Home">
  <span class="logo-slot college-slot" title="College Logo Space (assets/images/college-logo.png)">
    <img src="{root}assets/images/college-logo.png" alt="College Logo" onerror="{logo_err}">
    <span class="logo-placeholder" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 10l9-6 9 6M5 10v8m4-8v8m6-8v8m4-8v8M3 18h18M2 21h20"/></svg><span>College Logo</span></span>
  </span>
  <span class="logo-slot conf-slot" title="Conference Logo Space (assets/images/icieem-logo.png)">
    <img src="{root}assets/images/icieem-logo.png" alt="ICIEEM Logo" onerror="{logo_err}">
    <span class="logo-placeholder" aria-hidden="true"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M8 12h8M12 8v8"/></svg><span>ICIEEM Logo</span></span>
  </span>
  <span class="brand-sep" aria-hidden="true"></span>
  <span class="brand-text">
    <span class="brand-college">SRIET · Coimbatore</span>
    <span class="brand-name">ICIEEM 2027</span>
    <span class="brand-dept">Dept. of Civil Engineering</span>
  </span>
</a>
<button class="nav-toggle" aria-expanded="false" aria-label="Toggle navigation menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>Menu</button>
<nav aria-label="Main"><ul>{nav}</ul></nav>
<a class="btn nav-cta" href="{root}pages/submission.html">Submit paper</a>
</div></header>'''


SOC = {
    "f": "M14 8.5V6.8c0-.8.2-1.3 1.4-1.3H17V2.6C16.700 2.600 15.700 2.500 14.600 2.500c-2.400 0-4 1.500-4 4.100v1.900H8v3.200h2.600V21.500H14v-9.800h2.500l.4-3.200z",
    "i": "M7 2h10a5 5 0 015 5v10a5 5 0 01-5 5H7a5 5 0 01-5-5V7a5 5 0 015-5zm0 2a3 3 0 00-3 3v10a3 3 0 003 3h10a3 3 0 003-3V7a3 3 0 00-3-3zm5 3.500a4.500 4.500 0 110 9 4.500 4.500 0 010-9zm0 2a2.500 2.500 0 100 5 2.500 2.500 0 000-5zM17.500 6a1 1 0 110 2 1 1 0 010-2z",
    "l": "M4.500 9H8v11H4.500zM6.200 3.500a2 2 0 110 4 2 2 0 010-4zM10 9h3.300v1.500c.5-.9 1.700-1.800 3.400-1.800 3.500 0 4.300 2.300 4.300 5.300V20h-3.500v-5.200c0-1.300 0-2.800-1.800-2.800s-2 1.300-2 2.700V20H10z",
    "y": "M21.600 7.200a2.500 2.500 0 00-1.800-1.800C18.200 5 12 5 12 5s-6.200 0-7.800.4A2.500 2.500 0 002.400 7.200C2 8.800 2 12 2 12s0 3.200.4 4.800a2.500 2.500 0 001.800 1.800C5.800 19 12 19 12 19s6.200 0 7.800-.4a2.500 2.500 0 001.800-1.800c.4-1.600.4-4.800.4-4.800s0-3.200-.4-4.800zM10 15V9l5.200 3z",
}


def foot(root):
    fb = "this.replaceWith(Object.assign(document.createElement('span'),{className:'logo-fb',textContent:this.alt}))"
    soc = "".join(
        f'<a href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{name}">'
        f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{SOC[key]}"/></svg></a>'
        for key, name, url in [
            ("f", "Facebook", "https://www.facebook.com/sriet.example"),
            ("i", "Instagram", "https://www.instagram.com/sriet.example"),
            ("l", "LinkedIn", "https://www.linkedin.com/company/sriet-example"),
            ("y", "YouTube", "https://www.youtube.com/@sriet-example"),
        ]
    )
    col = lambda h, items: f'<div class="f-col"><h4>{h}</h4>' + "".join(f'<a href="#">{x}</a>' for x in items) + "</div>"
    ic = lambda d: f'<span class="ic"><svg viewBox="0 0 24 24">{d}</svg></span>'
    return f'''<section class="cta-band"><div class="cta-text cta-logo-text">
<img class="cta-logo" src="{root}assets/icons/squadronz logo.png" alt="SquadronZ">
<div class="association-copy" aria-label="In association with the Center for Continuing Education and Squadron 2K27">
<span class="association-prefix">IN ASSOCIATION WITH</span>
<span class="association-center">THE CENTER FOR CONTINUING EDUCATION</span>
<span class="association-and">&amp;</span>
<strong>SQUADRON 2K27</strong>
</div>
</div>
<div class="cta-img"><img src="{root}assets/images/college-building.jpg" alt="SRIET College Campus Building" onerror="this.parentElement.classList.add('noimg');this.remove()"></div></section>
<footer class="site-footer">
<div class="f-info"><div class="f-item">{ic('<path d="M12 21s-7-6.200-7-11a7 7 0 0114 0c0 4.800-7 11-7 11z"/><circle cx="12" cy="10" r="2.500"/>')}<div><h4>Address</h4><p>SF NO : 162, Athipalayam, Thudiyalur to Kovil palayam Road, Coimbatore, India – 641 110.</p></div></div>
<div class="f-item">{ic('<path d="M5 3h4l2 5-2.500 1.500a11 11 0 006 6L16 13l5 2v4a2 2 0 01-2 2A16 16 0 013 5a2 2 0 012-2z"/>')}<div><h4>Contact</h4><p>9842232948, 9944334638</p></div></div>
<div class="f-item">{ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>')}<div><h4>E-mail</h4><p><a href="mailto:icieem@sriet.ac.in">icieem@sriet.ac.in</a></p></div></div></div>
<div class="f-social-row"><h4>Follow SRIET</h4><div class="f-social">{soc}</div></div>
 </footer>
<script src="{root}js/main.js"></script><script src="{root}js/navigation.js"></script><script src="{root}js/dropdown.js"></script></body></html>'''


dl = "<ul class='timeline'>" + "".join(f"<li><b>{d}</b>{n}</li>" for n, d in DATES) + "</ul>"
tbl = "<table><tr><th>Milestone</th><th>Date</th></tr>" + "".join(f"<tr><td>{n}</td><td>{d}</td></tr>" for n, d in DATES) + "</table>"
L = lambda *x: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"

P = {
    "about": ("The International Conference on Civil Engineering brings researchers, practitioners and students together.", "<h2>Explore</h2><p>Read about the <a href='about-conference.html'>conference</a>, the <a href='department-civil.html'>Department of Civil Engineering</a>, or <a href='about-sriet.html'>SRIET</a>.</p>"),
    "about-conference": (
        "<strong>The International Conference on Innovations in Energy, Environmental sustainability and Material science (ICIEEM)</strong> is a transferring medium of academic experts and industrialists.",
        "<h2>About ICIEEM</h2>"
        "<p>Civil Engineers construct the entire world's framework. In doing so, they discreetly shape the historical backdrop of countries around the globe. The vast majority cannot envision existence without Civil Engineers' endless commitment to public health, safety, and way of life. By investigating civil engineering's impact in molding the world today, we can inventively imagine the advancement of tomorrow. High-rise buildings, bridges, subway stations, stunning airports, highways, and hydroelectric dams are part of the intriguing signs of human development and urbanization that Civil Engineers built.</p>"
        "<h2>Venue</h2>"
        "<p>Sri Ranganathar Institute of Engineering and Technology (SRIET), Athipalayam, Thudiyalur to Kovilpalayam Road, Coimbatore - 641 110.</p>"
        f"<p><a class='text-link' href='{MAP_URL}' target='_blank' rel='noopener noreferrer'>Open the conference venue in Google Maps →</a></p>",
    ),
    "department-civil": (
        "The Civil Engineering department is considered one of the oldest engineering disciplines, Civil Engineering involves planning, designing, and executing structural works.",
        "<h2>About Department</h2>"
        "<p>The profession deals with a wide variety of engineering tasks including designing, supervising, and construction activities of public works like roads, bridges, tunnels, buildings, airports, dams, waterworks, sewage systems, ports, etc., and offers a multitude of challenging career opportunities. The Department of Civil Engineering was started in the year 2010. The Department has well-experienced, dedicated faculty members with different fields of specialization. The Department is well equipped with the latest equipment in the Survey Lab, Strength of Materials Lab, Hydraulics Lab, Concrete &amp; Highway Engg Lab, CADD Lab, Soil Mechanics Lab and Environmental Engineering Lab.</p>",
    ),
    "about-sriet": (
        "Sri Ranganathar Institute of Engineering and Technology (SRIET) fosters academic excellence, creativity, and engineering leadership in Coimbatore.",
        "<h2>SRIET Profile</h2>"
        "<div class='profile-split'>"
        "<div class='profile-text'>"
        "<p><strong>Sri Ranganathar Institute of Engineering and Technology (SRIET)</strong> was established in 2011 through the vision of Dr. Madan A Sendhil to make a lasting contribution to society. Built as an innovative institution where curiosity, creativity, and intellectual growth drive academic excellence, SRIET develops strong problem-solving abilities and encourages service to the public good across traditional boundaries.</p>"
        "<p>SRIET&rsquo;s academic culture is anchored in a student-centered learning model. Its curriculum encourages students to think creatively, take intellectual initiative, and develop entrepreneurial problem-solving skills so they graduate ready to thrive as independent, innovative leaders in their fields.</p>"
        "</div>"
        "<figure class='profile-media'><img src='../assets/images/sriet-campus.jpg' alt='Sri Ranganathar Institute of Engineering and Technology Campus'></figure>"
        "</div>"
        "<h2>Campus Highlights</h2>" + L("Dedicated engineering departments and research laboratories", "Industry-aligned technical programmes and idea labs", "Active student chapters and national/international conferences"),
    ),
    "ethics": (
        "PUBLICATION ETHICS AND PUBLICATION MALPRACTICE STATEMENT (Based on Committee on Publication Ethics (COPE) Best Practice Guidelines for Editors)",
        "<h2>Ethical Guidelines for Journal/Proceedings Publication</h2>"
        "<p>The publication of an article in the peer-reviewed journal/proceedings published by publisher is process of permanent knowledge improvement. It is a direct reflection of the quality of the work of the authors and the institutions that support them. Peer-reviewed articles support and embody the scientific method. It is therefore important to agree upon standards of expected ethical behavior for all parties involved in the act of publishing: the author, the journal/conference proceeding editors, the peer reviewer, the publisher and the society of society-owned or sponsored journal/conference.</p>"
        "<p>Publisher takes their duties of guardianship over all stages of publishing extremely seriously and we recognize our ethical and other responsibilities. We are committed to ensuring that advertising, reprint or other commercial revenue has no impact or influence on editorial decisions. In addition, Editorial Board will assist in communications with other journals/conference proceedings and/or publishers where this is useful to editors.</p>"
        "<h2>Duties of Authors</h2>"
        "<h3>Reporting standards</h3>"
        "<p>Authors of reports of original research should present an accurate account of the work performed as well as an objective discussion of its significance. Underlying data should be represented accurately in the paper. A paper should contain sufficient detail and references to permit others to replicate the work. Fraudulent or knowingly inaccurate statements constitute unethical behavior and are unacceptable. Review and professional publication articles should also be accurate and objective, and editorial &lsquo;opinion&rsquo; works should be clearly identified as such.</p>"
        "<h3>Data access and retention</h3>"
        "<p>Authors may be asked to provide the raw data in connection with a paper for editorial review and should in any event be prepared to retain such data for a reasonable time after publication.</p>"
        "<h3>Originality and plagiarism</h3>"
        "<p>The authors should ensure that they have written entirely original works, and if the authors have used the work and/or words of others that this has been appropriately cited or quoted. Plagiarism takes many forms, from &lsquo;passing off&rsquo; another&rsquo;s paper as the author&rsquo;s own paper, to copying or paraphrasing substantial parts of another&rsquo;s paper (without attribution), to claiming results from research conducted by others. Plagiarism in all its forms constitutes unethical publishing behavior and is unacceptable. Generative AI and AI-assisted technologies should only be used in the writing process to improve the readability and language of the manuscript. The technology must be applied with human oversight and control and authors should carefully review and edit the result, as AI can generate authoritative-sounding output that can be incorrect, incomplete or biased. Authors are ultimately responsible and accountable for the contents of the work.</p>"
        "<h3>Multiple, redundant or concurrent publication</h3>"
        "<p>An author should not in general publish manuscripts describing essentially the same research in more than one book series or primary publication. Submitting the same manuscript to more than one book series concurrently constitutes unethical publishing behavior and is unacceptable. In general, an author should not submit for consideration in another book series a previously published paper.</p>"
        "<h3>Acknowledgement of sources</h3>"
        "<p>Proper acknowledgment of the work of others must always be given. Authors should cite publications that have been influential in determining the nature of the reported work. Information obtained privately, as in conversation, correspondence, or discussion with third parties, must not be used or reported without explicit, written permission from the source. Information obtained in the course of confidential services, such as refereeing manuscripts or grant applications, must not be used without the explicit written permission of the author of the work involved in these services.</p>"
        "<h3>Authorship of the paper</h3>"
        "<p>Authorship should be limited to those who have made a significant contribution to the conception, design, execution, or interpretation of the reported study. All those who have made significant contributions should be listed as co-authors. Where there are others who have participated in certain substantive aspects of the research project, they should be acknowledged or listed as contributors. The corresponding author should ensure that all co-authors have seen and approved the final version of the paper and have agreed to its submission for publication.</p>"
        "<h3>Hazards and human or animal subjects</h3>"
        "<p>If the work involves chemicals, procedures or equipment that have any unusual hazards inherent in their use, the author must clearly identify these in the manuscript. If the work involves the use of animal or human subjects, the author should ensure that the manuscript contains a statement that all procedures were performed in compliance with relevant laws and institutional guidelines and that the appropriate institutional committee(s) has approved them. Authors should include a statement in the manuscript that informed consent was obtained for experimentation with human subjects. The privacy rights of human subjects must always be observed.</p>"
        "<h3>Disclosure and conflicts of interest</h3>"
        "<p>All authors should disclose in their manuscript any financial or other substantive conflict of interest that might be construed to influence the results or interpretation of their manuscript. All sources of financial support for the project should be disclosed. Examples of potential conflicts of interest which should be disclosed include employment, consultancies, stock ownership, honoraria, paid expert testimony, patent applications/registrations, and grants or other funding. Potential conflicts of interest should be disclosed at the earliest stage possible.</p>"
        "<h3>Fundamental errors in published works</h3>"
        "<p>When an author discovers a significant error or inaccuracy in his/her own published work, it is the author&rsquo;s obligation to promptly notify the book series editor or publisher and cooperate with the editor to retract or correct the paper. If the editor or the publisher learns from a third party that a published work contains a significant error, it is the obligation of the author to promptly retract or correct the paper or provide evidence to the editor of the correctness of the original paper.</p>"
        "<h2>Duties of Editors</h2>"
        "<h3>Publication decisions</h3>"
        "<p>The editor of a peer-reviewed book series is responsible for deciding which of the articles submitted to the book series should be published, often working in conjunction with the relevant society (for society-owned or sponsored book series). The validation of the work in question and its importance to researchers and readers must always drive such decisions. The editor may be guided by the policies of the book series editorial board and constrained by such legal requirements as shall then be in force regarding libel, copyright infringement and plagiarism. The editor may confer with other editors or reviewers (or society officers) in making this decision.</p>"
        "<h3>Fair play</h3>"
        "<p>An editor should evaluate manuscripts for their intellectual content without regard to race, gender, sexual orientation, religious belief, ethnic origin, citizenship, or political philosophy of the authors.</p>"
        "<h3>Confidentiality</h3>"
        "<p>The editor and any editorial staff must not disclose any information about a submitted manuscript to anyone other than the corresponding author, reviewers, potential reviewers, other editorial advisers, and the publisher, as appropriate.</p>"
        "<h3>Disclosure and conflicts of interest</h3>"
        "<p>Unpublished materials disclosed in a submitted manuscript must not be used in an editor&rsquo;s own research without the express written consent of the author. Privileged information or ideas obtained through peer review must be kept confidential and not used for personal advantage. Editors should recuse themselves (i.e. should ask a co-editor, associate editor or other member of the editorial board instead to review and consider) from considering manuscripts in which they have conflicts of interest resulting from competitive, collaborative, or other relationships or connections with any of the authors, companies, or (possibly) institutions connected to the papers. Editors should require all contributors to disclose relevant competing interests and publish corrections if competing interest.</p>",
    ),
    "call-for-paper": (
        "ICIEEM 2024 invites full-length original research contributions from science, and engineering professionals from industries, R&D organizations, academic institutions, government departments, and research scholars from across the world.",
        "<p>The major topics covered by ICIEEM’24 but not limited, to the following themes:</p>"
        "<h2>1. Materials Science</h2>"
        "<p>Advanced materials, Biomaterials, Composite materials, Energy storage and conversion materials, Renewable materials, Functional materials, Nano materials, Building materials, Chemical materials, 3D materials, Smart/Intelligent materials/Intelligent systems, Magnetic materials, and smart materials for specific applications, MEMS and structural control, Active materials in MEMS applications, Materials property, and characterisation.</p>"
        "<h2>2. Renewable Energy</h2>"
        "<p>Energy-efficient Buildings, Energy &amp; Behavior, Transportation &amp; Water Systems, CO2 Capture, Bioenergy, Geothermal, Photovoltaics, Renewable Fuels, Solar Thermal &amp; Wind Energy.</p>"
        "<h2>3. Sustainable Environment</h2>"
        "<p>Eco-Friendly Environmental, Air Quality, Climate, Integrated Modeling, Land Use, Land Cover, Water.</p>"
        "<h2>4. Multi-disciplinary Innovations</h2>"
        "<p>Advanced structural materials, Green building materials and technology, Intelligent Transport Systems (ITS) for Sustainable transportation, Industrial and Domestic waste Management, Internet of Things (IoT) applications in Construction Industry, Machine learning techniques, Big data analysis in the geotechnical field, Post-disaster damage analysis using sophisticated image processing and statistical interpretation tools, transportation structures strengthened with smart power systems, additive manufacturing or 3D printing technology in construction, Novel cementitious mixtures, Advancements in the structural health monitoring systems integrated with IoT.</p>"
        "<p><a class='btn' href='submission.html'>Submit your paper</a></p>",
    ),
    "committee": (
        "Organizing Committee of ICIEEM.",
        "".join(
            f"<h2>{role}</h2><div class='committee-grid'>"
            + "".join(
                f"<div class='member-card'>"
                f"<div class='member-photo'><img src='../assets/images/committee/{img}' alt='{name}' onerror=\"this.parentElement.classList.add('noimg');this.remove()\"></div>"
                f"<h3>{name}</h3><p>{desc}</p></div>"
                for name, desc, img in members
            )
            + "</div>"
            for role, members in COMMITTEE
        ),
    ),
    "acknowledgment": ("We thank everyone who made ICIEEM possible.", "<h2>Supporters</h2>" + L("Management and Principal", "Sponsors and funding agencies", "Technical partners and professional bodies", "Reviewers, volunteers and student teams")),
    "peer-review": (
        "Peer Review Policy – ICIEEM 2027 Conference Proceedings",
        "<h2>1. Initial Submission</h2>"
        + L(
            "<strong>Manuscript Upload:</strong> Authors must submit their complete papers via the official conference submission portal before the announced deadline.",
            "<strong>Submission Standards:</strong> Papers should comply with the prescribed formatting and style requirements. Submissions must be original, unpublished, and not under review by any other conference or journal.",
        )
        + "<h2>2. Preliminary Screening</h2>"
        + L(
            "<strong>Editorial Review:</strong> Each manuscript will first undergo an editorial check to confirm its alignment with the conference themes, formatting guidelines, and basic quality requirements.",
            "<strong>Plagiarism Verification:</strong> All submissions will be scanned using plagiarism detection software. Any paper with unacceptable levels of similarity will be rejected outright.",
        )
        + "<h2>3. Reviewer Allocation</h2>"
        + L(
            "<strong>Assignment of Experts:</strong> The Technical Program Committee (TPC) will designate at least two reviewers who specialize in the relevant subject area.",
            "<strong>Review Format:</strong> The process will follow a single-blind model—reviewers will know the authors&rsquo; identities, while authors will not know the reviewers.",
        )
        + "<h2>4. Review Process</h2>"
        + "<ul>"
        + "<li><strong>Assessment Parameters:</strong> Reviewers will evaluate manuscripts based on:"
        + L(
            "Relevance to conference scope",
            "Originality and contribution to knowledge",
            "Technical accuracy and methodological rigor",
            "Quality of presentation and organization",
            "Adequacy of literature review and referencing",
            "Impact and importance of findings",
        )
        + "</li>"
        + "<li><strong>Reviewer Feedback:</strong> Detailed reports will be provided with constructive comments. Recommendations will fall under one of four categories: Accept, Minor Revision, Major Revision, or Reject.</li>"
        + "</ul>"
        + "<h2>5. Editorial Decision</h2>"
        + L(
            "<strong>Synthesis of Reviews:</strong> The TPC will consider all reviewer feedback before making a decision. In cases of conflicting evaluations, a third reviewer may be consulted.",
            "<strong>Author Notification:</strong> Authors will be informed of the decision and will receive reviewer comments. If revisions are requested, a resubmission deadline will be specified.",
        )
        + "<h2>6. Revision and Resubmission</h2>"
        + L(
            "<strong>Revised Papers:</strong> Authors must resubmit revised manuscripts with a response document addressing reviewer comments.",
            "<strong>Further Review:</strong> In cases of major revisions, the revised submission may be sent back to the same reviewers for re-evaluation.",
        )
        + "<h2>7. Final Decision</h2>"
        + L(
            "<strong>Acceptance:</strong> The TPC will finalize decisions after reviewing the revised versions.",
            "<strong>Official Communication:</strong> Accepted authors will receive an acceptance letter along with instructions for preparing the final manuscript for publication.",
        )
        + "<h2>8. Preparation for Publication</h2>"
        + L(
            "<strong>Camera-Ready Copy:</strong> Authors must upload the final version of their paper in line with publisher formatting guidelines.",
            "<strong>Final Checks:</strong> The editorial team will carry out proofreading and formatting consistency checks.",
            "<strong>Proceedings Assembly:</strong> All accepted and finalized papers will be compiled into the official conference proceedings, which will be published and indexed in recognized academic databases.",
        )
        + "<h2>9. Post-Conference Requirements</h2>"
        + L(
            "<strong>Mandatory Presentation:</strong> Inclusion in the proceedings requires authors to present their papers during the conference.",
            "<strong>Digital Access:</strong> Published proceedings will be accessible online through the publisher&rsquo;s platform and shared with registered participants.",
        ),
    ),
    "venue": (
        "The conference takes place on our college campus.",
        "<h2>Address</h2>"
        "<p>Sri Ranganathar Institute of Engineering and Technology (SRIET).<br>"
        "Athipalayam, Coimbatore,<br>"
        "Tamilnadu, India<br>"
        "College Phone:<br>"
        "Conference Phone:</p>"
        "<h2>Getting here</h2>"
        "<p>Getting to Sri Ranganathar Institute of Engineering and Technology (SRIET).</p>"
        "<p><strong>Nearest Airport:</strong><br>"
        "1) Coimbatore – Sitra Airport.<br>"
        "Distance: 15.2 km, 30 Minutes travel</p>"
        "<p><strong>Nearest Railway stations:</strong><br>"
        "1) Coimbatore Junction - Distance 17.2 km<br>"
        "2) Pothanur Junction - Distance 22.2 km</p>"
        "<p><strong>Nearest Bus Stand:</strong><br>"
        "1) Coimbatore Bus stand (Singanallur) - Distance 20.2 km</p>"
        "<h2>Map</h2>"
        f"<p><a class='text-link' href='{MAP_URL}' target='_blank' rel='noopener noreferrer'>Open the conference venue in Google Maps →</a></p>",
    ),
    "places-to-visit": (
        "Explore the top 10 visiting places in and around Coimbatore during your visit.",
        "<h2>Top 10 Visiting Places in Coimbatore</h2><div class='places-grid'>"
        + "".join(
            f"<article class='place-card'>"
            f"<div class='place-img'><img src='../assets/images/places/{img}' alt='{name}' onerror=\"this.parentElement.classList.add('noimg');this.remove()\"></div>"
            f"<div class='place-body'><h3>{idx}. {name}</h3><p>{desc}</p></div>"
            f"</article>"
            for idx, (name, desc, img) in enumerate(
                [
                    ("Adiyogi Shiva Statue &amp; Isha Yoga Center", "Standing 112 feet tall at the foothills of the Velliangiri Mountains, the Adiyogi Shiva bust is recognized by Guinness World Records as the largest bust sculpture in the world, alongside the serene Dhyanalinga.", "adiyogi.jpg"),
                    ("Marudhamalai Murugan Temple", "Perched on a scenic 600-foot granite hill, this 12th-century Dravidian temple dedicated to Lord Murugan offers panoramic views of Coimbatore and the surrounding green hills.", "marudhamalai.jpg"),
                    ("Gedee Car Museum", "A paradise for automobile enthusiasts displaying a rare, meticulously maintained collection of vintage and classic cars from the UK, France, Germany, Japan, and the US.", "gedee-car-museum.jpg"),
                    ("Siruvani Waterfalls (Kovai Kutralam)", "Located inside the dense tropical forests of the Western Ghats, famous for its pristine beauty and the Siruvani Dam, reputed to have some of the sweetest-tasting natural water in the world.", "siruvani-waterfalls.jpg"),
                    ("Perur Pateeswarar Temple", "An ancient Chola-era temple dedicated to Lord Shiva and Goddess Parvati, renowned for its intricate stone carvings, pillars, and the Golden Hall (Kanaka Sabhai).", "perur-temple.jpg"),
                    ("VOC Park and Zoo", "Situated in the heart of Coimbatore, this popular recreational hub named after V.O. Chidambaram Pillai features a children's park, zoological enclosure, toy train, and aquarium.", "voc-park.jpg"),
                    ("GD Naidu Museum / Regional Science Centre", "Dedicated to scientist and inventor G.D. Naidu, featuring interactive science exhibits, electronics, and technological innovations for students and tech enthusiasts.", "gd-naidu-museum.jpg"),
                    ("Monkey Falls (Kaviyaruvi)", "Located near Aliyar Dam on the way to Valparai, surrounded by evergreen forests and rocky cliffs with cool, crystal-clear mountain stream waters.", "monkey-falls.jpg"),
                    ("Eachanari Vinayagar Temple", "Located about 10 km from the city center, this prominent temple houses a majestic 6-foot-tall idol of Lord Ganesha.", "eachanari-temple.jpg"),
                    ("Aliyar Dam and Park", "At the foothills of the Valparai mountain ranges with views of the Anamalai Hills, featuring a landscaped park, aquarium, and boating facilities.", "aliyar-dam.jpg"),
                ],
                1,
            )
        )
        + "</div>",
    ),
    "keynote-speakers": (
        "Conference leadership, editors, and advisory committees.",
        "<h2>Chief Patrons</h2>"
        + L(
            "Dr. Madan A Sendhil – Chairman, SRIET",
            "Prof. S. Shanmugam – Managing Trustee, SRIET",
        )
        + "<h2>Patrons</h2>"
        + L(
            "Dr. H. Ganesan – Principal, SRIET",
            "Dr. R. Thenmozhi – Academic Advisor, SRIET",
        )
        + "<h2>Convenor</h2>"
        + L("Dr. A. Suresh Kumar – Professor &amp; Head, Department of Civil Engineering, SRIET")
        + "<h2>Organizing Chair</h2>"
        + L(
            "Mr. K. Vijay Sankar, Assistant Professor, Department of Civil Engineering, SRIET",
            "Mr. S. Pream Kumar, Assistant Professor, Department of Civil Engineering, SRIET",
        )
        + "<h2>Conference Secretarys</h2>"
        + L(
            "Mrs. U. Nandhini, Assistant Professor, Department of Civil Engineering, SRIET",
            "Mrs. M. P. Meera, Assistant Professor, Department of Civil Engineering, SRIET",
        )
        + "<h2>Proceedings Editors</h2>"
        + L(
            "Dr Sivaganesan Selvaraj, Research Assistant Professor, Department of Civil and Environmental Engineering, The Hong Kong Polytechnic University (HK PolyU).",
            "Dr. R. Thenmozhi, Professor/ Academic Advisor, SRIET.",
        )
        + "<h2>International Advisory Committee</h2>"
        + L(
            "Dr Sivaganesan Selvaraj, Research Assistant Professor, Department of Civil and Environmental Engineering, The Hong Kong Polytechnic University (HK PolyU).",
            "Dr. Gasim Hayder, Associate Professor, Assistant Dean for Research and Graduate Studies, Civil and Environmental Engineering Department, College of Engineering and Architecture, University of Nizwa, Oman.",
            "Dr Jonathan Oti, Professor, Faculty of Computing, Engineering and Science, Civil Engineering, <a href=\"https://scholar.google.com/citations?view_op=view_org&amp;hl=en&amp;org=5531881320892209618\" target=\"_blank\" rel=\"noopener noreferrer\">University of South Wales</a>.",
            "Dr. P. A. Muhammed Basheer, Structural Engineering, University of Leeds, UK.",
            "Prof. Dr. Subash Thanappan, Professor, Head of the Department of Civil Engineering, KAAF University, Ghana.",
            "Dr. Prem Kumar Vagestan, Assistant Professor, Department of Civil Engineering, Faculty of Engineering and Technology, Villa College in Malé, Maldives.",
        )
        + "<h2>National Advisory Committee</h2>"
        + L(
            "Dr. Madan A Sendhil – Chancellor Rathinam Global University, Chairman – SRIET.",
            "Prof. S. Shanmugam - Chairman United Institutions, Managing Trustee – SRIET.",
            "Dr. Gangolu Appa Rao, Professor, Department of Civil Engineering, IIT Madras.",
            "Dr. Prabakar Jayaraman, Chief Scientist at CSIR-Structural Engineering Research Centre (SERC), Chennai.",
            "Dr. R. Siva Chidambaram, Principal Scientist/Associate Professor at Central Building Research Institute (CBRI), Roorkee, Uttarakhand (India).",
            "Dr. Murugan S. Researcher at the Indira Gandhi Centre for Atomic Research (IGCAR) in Kalpakkam, Tamil Nadu.",
            "Dr. T. Palanisamy is an Associate Professor, Department of Civil Engineering at the National Institute of Technology Karnataka (NITK), Surathkal.",
            "Dr. S. T. Ramesh, Professor HAG, Civil Engineering / Dean Academic, NIT Trichy.",
            "Dr. Prakash Nanthagopalan, Professor, Department of Civil Engineering and Associate Dean (EHS/IPS-III), IIT Bombay.",
            "Dr. S. Parivallal. Chief Scientist and Advisor (Management), CSIR–Structural Engineering Research Centre (CSIR-SERC), Chennai, India.",
            "Dr. R. Vedalakshmi, Retired Scientist-G (formerly Principal Scientist), CSIR–CECRI, Karaikudi, Tamil Nadu.",
            "Dr. K. Mahendran, Retired Professor &amp; Director, Gandhigram Rural Institute-Deemed to be University, Dindigul, Tamil Nadu, India.",
            "Dr. J. Jayapal, Assistant Professor, Department of Civil Engineering, NIT Jamshedpur.",
            "Dr. Haridharan M K, Assistant Professor, Department of Civil Engineering, National Institute of Technology, Arunachal Pradesh (NITAP).",
            "Dr. L. Parthiban (Parthiban Loganathan), Associate Professor, Vellore Institute of Technology (VIT), Vellore.",
        )
        + "<h2>Conference Coordinators</h2>"
        + L(
            "Mrs. M. Priyanka - Assistant Professor, Civil, SRIET",
            "Mr. K. Aswin Kumar - Assistant Professor, Civil, SRIET",
            "Mrs. A. Srinisha - Assistant Professor, Civil, SRIET",
        ),
    ),
    "contact": ("Write to the organizing team.", "<h2>Email</h2><p><a href='mailto:icieem@gmail.com'>icieem@gmail.com</a></p><h2>Phone</h2><p><a href='tel:+919842232948'>9842232948</a>, <a href='tel:+919944334638'>9944334638</a></p><h2>Address</h2><p>Department of Civil Engineering, Sri Ranganathar Institute of Engineering and Technology, Coimbatore.</p>"),
    "important-dates": ("Plan your submission around these dates.", "<h2>Schedule</h2>" + tbl),
    "submission": (
        "Authors are requested to submit their full-length papers through the <strong>CMT (Conference Management Toolkit) online submission portal</strong> using their registered login credentials. The manuscript must be prepared strictly according to the attached E3S Web of Conferences template and submission guidelines. Authors are advised to ensure that the plagiarism similarity index is below 20% before uploading their papers.",
        "<p style='display:flex;gap:12px;flex-wrap:wrap'>"
        "<a class='btn' href='../assets/Docs/how_to_submit.pdf' target='_blank' rel='noopener'>How to Submit</a>"
        "<a class='btn' href='../assets/Docs/E3S%20Template.docx' target='_blank' rel='noopener'>Paper Template</a>"
        "</p>",
    ),
    "publication": (
        "Selected papers will be published in E3S Web of Conferences (Scopus-indexed) after a peer review process.",
        "<h2>ICIEEM 2027 - Selected papers will be published in E3S Web of Conferences (Scopus-indexed) after a peer review process</h2>"
        + L(
            "The Article Processing Fee for the E3S Web of Conferences is <strong>120 Euros (excluding the conference registration fee)</strong>.",
            "A fee waiver of <strong>20 Euro per paper</strong> will be provided for <strong>international co-authors</strong>.",
            "Preference will be given to manuscripts with international collaborations.",
        ),
    ),
    "registration": (
        "At least one author must register for each accepted paper.",
        "<h2>Registration Fee (Excluding Publication)</h2>"
        "<table><tr><th>Category</th><th>India</th><th>Foreign</th></tr>"
        "<tr><td>Industry</td><td>Rs. 5000/-</td><td>300 USD</td></tr>"
        "<tr><td>Academia</td><td>Rs. 3000/-</td><td>200 USD</td></tr>"
        "<tr><td>Students/Scholars</td><td>Rs. 2500/-</td><td>100 USD</td></tr></table>",
    ),
}

for s, (lead, body) in P.items():
    t = title(s)
    grp = next((g for g, l in SIDE if s in l), None)
    side = '<aside class="side">' + "".join(f'<a href="{x}.html">{title(x)}</a>' for x in dict(SIDE)[grp]) + "</aside>" if grp else '<aside class="side"></aside>'
    crumb = f'<a href="../index.html">Home</a> / {grp + " / " if grp else ""}{t}'
    with open(f"pages/{s}.html", "w") as f:
        f.write(
            head("../", t, False, s)
            + f'<section class="banner"><div class="wrap"><p class="crumbs">{crumb}</p><h1>{t}</h1></div></section><main class="page"><div class="wrap">{side}<div class="content"><p class="lead">{lead}</p>{body}</div></div></main>'
            + foot("../")
        )

th = "".join(
    f'<article class="theme-card"><span class="theme-num">0{i+1}</span><h3>{a}</h3><p>{b}</p></article>'
    for i, (a, b) in enumerate(THEMES)
)
th += (
    '<article class="theme-cta">'
    '<div><small>Call for Papers</small><h3>Submit Your Research</h3>'
    '<p>Share original papers, case studies, and technical reviews with peer reviewers.</p></div>'
    '<a class="btn" href="pages/call-for-paper.html">View Call for Paper</a>'
    '</article>'
)

tl = "<ul class='timeline'>" + "".join(f"<li><b>{d}</b>{n}</li>" for n, d in DATES) + "</ul>"
ppl = "".join(
    f"<div class='person'><div class='person-photo'><img src='assets/images/committee/{img}' alt='{name}' loading='lazy' onerror=\"this.parentElement.classList.add('noimg');this.remove()\"></div>"
    f"<b>{name}</b><span>{role}</span><p>{desc}</p></div>"
    for role, members in COMMITTEE
    for name, desc, img in members
)

home = head("", "Home", True, "index") + f'''<section class="hero">
  <div class="wrap">
    <div>
      <span class="chip">Department of Civil Engineering · SRIET</span>
      <h1>ICIEEM 2027</h1>
      <p class="sub edition-badge">First Edition</p>
      <p class="sub hero-full-title">The International Conference on Innovations in <span>Energy</span>, <span>Environmental sustainability</span> and <span>Material science</span></p>
      <p class="hero-desc">Advancing resilient structures, sustainable infrastructure, and field-ready engineering research through academic and industry collaboration.</p>
      <div class="cta">
        <a class="btn" href="pages/submission.html">Submit a paper</a>
        <a class="btn ghost" href="pages/registration.html">Register now</a>
      </div>
      <div class="hero-meta">
        <span><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>19–20 February 2027</span>
        <span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>On Campus · Coimbatore</span>
        <span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 12l2 2 4-4"/><circle cx="12" cy="12" r="9"/></svg>Double-Blind Peer Review</span>
      </div>
    </div>
    <div class="hero-visual">
      <div class="campus-showcase">
        <img src="assets/images/hero-building.png" alt="Sri Ranganathar Institute of Engineering and Technology Campus">
        <span class="campus-badge">Host Campus · SRIET</span>
      </div>
      <aside class="glance">
        <h3>Conference at a glance</h3>
        <dl>
          <div><dt>Dates</dt><dd>19–20 February 2027</dd></div>
          <div><dt>Venue</dt><dd>SRIET Campus, Coimbatore</dd></div>
          <div><dt>Abstract deadline</dt><dd>15 January 2027</dd></div>
          <div><dt>Format</dt><dd>On campus</dd></div>
        </dl>
      </aside>
    </div>
  </div>
</section>

<section class="stripe">
  <div class="wrap">
    <p>Conference begins in<small>19 February 2027, 9:00 AM</small></p>
    <div class="count" id="count" aria-live="polite"></div>
  </div>
</section>

<section class="section" id="overview">
  <div class="wrap intro-grid">
    <div class="intro">
      <span class="eyebrow">Conference Overview</span>
      <p class="lead">Safer, stronger and more sustainable infrastructure starts with shared knowledge. ICIEEM brings engineers, researchers and students together to share it.</p>
      <div class="facts">
        <div><b>2</b><span>days of keynotes, paper sessions &amp; workshops</span></div>
        <div><b>7</b><span>themes across civil engineering</span></div>
        <div><b>2</b><span>expert reviewers for every paper</span></div>
      </div>
    </div>
    <figure class="editorial-frame">
      <img src="assets/images/conference-symposium.jpg" alt="International civil engineering conference keynote session in university auditorium">
      <figcaption class="editorial-caption">Keynote Lectures &amp; Technical Sessions <span>ICIEEM 2027</span></figcaption>
    </figure>
  </div>
</section>

<section class="section alt" id="about">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Academic Excellence</span><h2>About the Conference &amp; Host Department</h2></div>
      <p class="section-sub">Bridging fundamental civil engineering research with modern construction practice at Sri Ranganathar Institute of Engineering and Technology.</p>
    </div>
    <div class="two">
      <article class="feature-card">
        <div class="feature-media">
          <img src="assets/images/civil-infrastructure.png" alt="Modern cable-stayed civil engineering bridge and sustainable waterfront">
          <span class="feature-tag">About the Conference</span>
        </div>
        <div class="feature-body">
          <h3>About the conference</h3>
          <p>Organized by the Department of Civil Engineering, ICIEEM covers design, construction and practice across the discipline.</p>
          <a class="text-link" href="pages/about-conference.html">Read about the conference →</a>
        </div>
      </article>
      <article class="feature-card">
        <div class="feature-media">
          <img src="assets/images/civil-lab.jpg" alt="Civil engineering students and faculty testing structures in campus laboratory">
          <span class="feature-tag">Host Department</span>
        </div>
        <div class="feature-body">
          <h3>Department of Civil Engineering</h3>
          <p>The department prepares engineers for the built environment through teaching, laboratory work and industry projects.</p>
          <a class="text-link" href="pages/department-civil.html">Visit the department →</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section" id="themes">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Technical Tracks</span><h2>Conference themes</h2></div>
      <p class="section-sub">Authors are invited to submit original research manuscripts and field case studies across seven specialized domains.</p>
    </div>
    <div class="themes">{th}</div>
  </div>
</section>

<section class="section alt" id="dates">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Schedule</span><h2>Important dates</h2></div>
      <p class="section-sub">Key submission, review, and registration milestones for ICIEEM 2027.</p>
    </div>
    {tl}
  </div>
</section>

<section class="section" id="committee">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Leadership</span><h2>Organizing committee</h2></div>
      <a class="text-link" href="pages/committee.html">See the full committee →</a>
    </div>
    <div class="people">{ppl}</div>
  </div>
</section>

<section class="section dark" id="info">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Author Workflow</span><h2>Submit, publish, register</h2></div>
    </div>
    <div class="info3">
      <article><span class="step-pill">Step 01 · Review</span><h3>Submission</h3><p>Send full papers of 6–8 pages. Two reviewers check each paper.</p><a class="btn" href="pages/submission.html">Read guidelines</a></article>
      <article><span class="step-pill">Step 02 · Proceedings</span><h3>Publication</h3><p>Accepted papers appear in the proceedings. Selected papers go to partner journals.</p><a class="btn" href="pages/publication.html">See details</a></article>
      <article><span class="step-pill">Step 03 · Participation</span><h3>Registration</h3><p>One author per accepted paper must register. Early fees close 15 March 2027.</p><a class="btn" href="pages/registration.html">Register</a></article>
    </div>
  </div>
</section>

<section class="section alt" id="venue">
  <div class="wrap">
    <div class="section-head">
      <div><span class="eyebrow">Location &amp; Inquiries</span><h2>Venue &amp; Contact</h2></div>
    </div>
    <div class="venue-grid">
      <div class="venue-card">
        <h3>Conference Venue</h3>
        <p>Sri Ranganathar Institute of Engineering and Technology<br>Athipalayam, Thudiyalur to Kovilpalayam Road, Coimbatore – 641 110</p>
        <div class="venue-photo">
          <img src="assets/images/college-building.jpg" alt="SRIET College Campus Building">
          <span>Main Academic Campus · Coimbatore</span>
        </div>
        <div class="map"><a class="text-link" href="https://maps.app.goo.gl/4YttgimQ5gUBbNv57" target="_blank" rel="noopener noreferrer">Open venue in Google Maps →</a></div>
        <p style="margin-top:16px"><a class="text-link" href="pages/venue.html">Directions &amp; travel details →</a></p>
      </div>
      <div class="contact-card">
        <h3>Contact Organizing Desk</h3>
        <p style="color:var(--steel)">Reach out to the conference secretariat for paper submission, sponsorship, or accommodation support.</p>
        <div class="contact-list">
          <div class="contact-row">
            <span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg></span>
            <div><strong>Email</strong><a href="mailto:icieem@gmail.com">icieem@gmail.com</a></div>
          </div>
          <div class="contact-row">
            <span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 006 6L16 14l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></svg></span>
            <div><strong>Phone</strong><p><a href="tel:+919842232948">9842232948</a>, <a href="tel:+919944334638">9944334638</a></p></div>
          </div>
          <div class="contact-row">
            <span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg></span>
            <div><strong>Department</strong><p>Department of Civil Engineering, SRIET</p></div>
          </div>
        </div>
        <a class="btn outline" href="pages/contact.html">All contact details</a>
      </div>
    </div>
  </div>
</section>''' + foot("")

with open("index.html", "w") as f:
    f.write(home)

with open("README.md", "w") as f:
    f.write(
        "# ICIEEM Website\nOpen `index.html`.\n\n"
        "## Images in assets/images/\n"
        "- `college-building.jpg` (3045 x 1232) for hero, venue, and footer banner\n"
        "- `hero-building.png` for the hero campus showcase\n"
        "- `conference-symposium.jpg`, `civil-infrastructure.png`, `civil-lab.jpeg` for homepage editorial sections\n"
        "- `isdcp-logo.png`, `college-logo.png` for the reserved header & footer logo slots\n"
        "- `footer-sketch.png` (optional white line drawing of the building, transparent PNG)\n"
        "- `infygain-logo.png` (optional)\n\n"
        "## Edit\n"
        "- Countdown date: `js/main.js`\n"
        "- Shared content: `build.py`, then `python3 build.py`\n"
        "- Colours: top of `css/style.css` (`--ink:#140F86`)\n"
    )
