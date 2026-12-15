import html
E_="aziz.alzamil2@gmail.com"
NAV=[("home","Home"),("projects","Projects"),("about","About")]
ACTIVE={s:"projects" for s in ("dallal","mantle","pimo","kuwaitarchive","arduino","pimo-privacy","mantle-privacy")}
def proj(slug,cmd,name,summary,meta,body):
    m="".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k,v in meta)
    return f'<p class="tag">{cmd}</p><h1 data-type>{name}</h1><p class="lead">{summary}</p><dl class="meta">{m}</dl>{body}'
def page(slug,title,body,narrow=False):
    nav="".join(f'<a href="{s}.html"{" class=on" if s==ACTIVE.get(slug,slug) else ""}>./{n.lower()}</a>' for s,n in NAV)
    open(f"{slug}.html","w").write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><link rel="icon" href="favicon.png">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Code+Pro:wght@400;700&display=swap"><link rel="stylesheet" href="style.css"></head>
<body class="p-{slug}"><header><a class="brand" href="home.html"><span class="pr">&gt;</span> abdulaziz<span class="pr">@</span>alzamil<span class="cur">_</span></a><nav>{nav}</nav></header>
<main{' class="narrow"' if narrow else ''}>{body}</main>
<footer><span>© 2026 Abdulaziz Alzamil</span><span class="pp">Privacy Policy <a href="pimo-privacy.html">./pimo</a><i>│</i><a href="mantle-privacy.html">./mantle</a></span></footer><script src="script.js"></script></body></html>''')
T="Abdulaziz Alzamil"
def card(href,img,label,desc=""): return f'<a class="card" href="{href}.html"><div class="t{" cream" if img=="dallal-logo" else ""}"><img src="img/{img}.png" alt="{label}"></div><span>{label}</span>'+(f'<em>{desc}</em>' if desc else "")+'</a>'
page("home",T,f'''<section class="hero"><div><p class="tag">$ whoami</p><h1 data-type>Hi, I'm Abdulaziz Alzamil</h1><p class="role">Electrical &amp; Computer Engineer</p><p>I build simple technology products that solve real problems.</p></div><img src="img/home-1.png" alt="Mantle app development"></section>
<h2 class="center sec">Featured Projects</h2><div class="grid">{card("dallal","dallal-logo","Dallal")}{card("pimo","home-2","Pimo Focus Timer")}{card("kuwaitarchive","home-3","KuwaitArchive")}{card("mantle","home-4","Mantle")}{card("arduino","home-5","Golden Arduino")}</div>
<p class="center" style="margin-top:56px">Other Projects Coming Soon...</p><p class="center">Get in touch at <a href="mailto:{E_}">{E_}</a></p>''')
page("mantle",T+" - Mantle",proj("mantle","$ cat mantle.md","Mantle","A calm, private planner for the things you do every day and the things you're working towards.",
[("Role","Design &amp; development, end to end"),("Built with","Flutter · Hive · local notifications"),("Languages","English · Arabic (RTL)")],
f'''<section class="hero"><img src="img/mantle-shot-1.webp" alt="Mantle Today screen" style="max-width:380px;margin:auto"><div>
<h2>Overview</h2><p>I designed and built Mantle end to end in Flutter, from the data model to the store submission.</p>
<p>It brings routines, one-off tasks, multi-stage projects and a scrapbook-style goals board into a single Today view, with a weekly report that tracks routine completion over time.</p></div></section>
<h2>What it does</h2><div class="shots five">{"".join(f'<img src="img/mantle-shot-{i}.webp" alt="Mantle screenshot {i}">' for i in (2,3,4,5))}</div>
<ul class="feat"><li><b>Build habits that stick.</b> Recurring routines with set days and times, plus a weekly report on how consistently you complete them.</li>
<li><b>Stay on top of every task.</b> One-off tasks with optional subtasks and times.</li>
<li><b>Track projects, stage by stage.</b> Customizable multi-stage projects.</li>
<li><b>Capture plans, ideas and goals.</b> A scrapbook-style goals board with notes you review on a schedule.</li></ul>
<h2>Under the hood</h2><p>Everything is stored locally with Hive, so there are no accounts or servers, and local notifications handle reminders. Backup and restore make it easy to move between phones.</p>
<p>The interface ships with five custom themes (Coffee, Steel, Desktop, Library and Terminal) and a full Arabic translation with right-to-left layout.</p>
<p><a href="mantle-privacy.html">Mantle Privacy Policy</a></p>'''))
page("about",T+" - About",f'''<img class="wide" src="img/about-1.jpg" alt="Lab bench with electronics"><h2 style="margin-top:36px">About Me</h2>
<p>I’m Abdulaziz Alzamil, an electrical and computer engineer with an interest in building simple, useful technology products.</p>
<p>My work focuses on small software tools, experimental projects, and ideas that sit at the intersection of engineering, business, and technology. I enjoy designing practical applications, exploring new concepts, and developing projects that solve everyday problems.</p>
<p>This site serves as a small portfolio of projects I’ve built or am currently experimenting with.</p>
<h3>Education</h3><p><b>Pepperdine University</b><br>MS in Global Business</p><p><b>University of Colorado Boulder</b><br>BS Electrical &amp; Computer Engineering<br>Minor in Computer Science</p>
<h3>Experience</h3><p>Wafra Inc — Alternative Invesments Intern</p><p>Kuwait Finance House — Technology Office Intern</p><p>SparkFun Electronics — Engineering Capstone Project</p><p>Pixil International — Software Development Intern</p>
<h3>Contact me at <a href="mailto:{E_}">{E_}</a></h3>''',True)
page("projects",T+" - Projects",f'''<p class="tag">$ ls projects/</p><h1 data-type>Projects</h1>
<p>Small, focused products and experiments, from shipped apps to hardware I built from scratch.</p>
<div class="grid">{card("dallal","dallal-logo","Dallal","Where and what physical business to start in Kuwait.")}{card("mantle","home-4","Mantle","A private life organizer for routines, tasks, projects and goals.")}{card("pimo","home-2","Pimo Focus Timer","A minimalist focus timer for deep work sessions.")}{card("kuwaitarchive","home-3","KuwaitArchive","A digital archive of Kuwait's urban evolution.")}{card("arduino","home-5","Golden Arduino","An Arduino-compatible board designed from scratch.")}</div>
''')
page("dallal",T+" - Dallal",proj("dallal","$ cat dallal.md","Dallal","Your guide to a business location in Kuwait. Where to open? It helps you decide, honestly.",
[("Type","Web app"),("Focus","Physical business location"),("Languages","English · Arabic"),("Access","No account needed")],
f'''<p><a class="btn" href="https://www.dallal-kw.com" target="_blank" rel="noopener">Visit dallal-kw.com ↗</a></p>
<img class="wide" src="img/dallal-1.webp" alt="Dallal home screen" style="margin:28px 0">
<h2>Overview</h2><p>Dallal is a website that tells you where, and what kind of, physical business to start in Kuwait. You either bring an idea and check it, or you don't know where to start and it shows you where the gaps are.</p>
<p>Results are estimates from public data that does not list every shop, and the site says so upfront.</p>
<h2>How it works</h2>
<section class="step"><div><p class="tag">01 / Find</p><h3>Pick a business, see the gaps</h3><p>Choose from 20 business types, from cafés and clinics to gyms and tailors. Dallal shows which areas are missing that kind of business.</p></div><img src="img/dallal-4.png" alt="Business type picker"></section>
<section class="step"><div><p class="tag">02 / Choose</p><h3>An honest score for each area</h3><p>Every area gets a label, such as Opportunity or Saturated, and a score, with plain-language reasons: how many competitors are nearby, what similar areas would have, and how much residents spend.</p></div><img src="img/dallal-5.png" alt="Opportunity result for a gym"></section>
<section class="step"><div><p class="tag">03 / Check</p><h3>Competitors on a map</h3><p>Dive into any area to see competitors within 1 and 2 km, how the area ranks, and a map with the nearest competitors and their distances.</p></div><img src="img/dallal-2.png" alt="Saturated result for a clinic"></section>
<div class="gal"><img src="img/dallal-3.webp" alt="Competitor map"></div>
<section class="step"><div><p class="tag">04 / Simulate</p><h3>Run the numbers</h3><p>Approve an idea and Dallal estimates customers per day, monthly revenue and profit ranges, and how long break-even is likely to take, from 4,000 model runs. It's framed as ranges, not a guarantee, and it can produce a preliminary feasibility study in your language.</p></div><img src="img/dallal-6.png" alt="Simulation results"></section>
<p>Map data © OpenStreetMap contributors, Overture Maps Foundation.</p>'''))
page("pimo",T+" - Pimo",proj("pimo","$ cat pimo.md","Pimo","A minimalist focus timer. Structure your work sessions, eliminate distractions, and regain focus.",
[("Type","Mobile app"),("Platforms","iOS · Android"),("Data","On-device only")],
f'''<section class="hero"><img src="img/pimo-1.png" alt="Pimo timer screen" style="max-width:340px;margin:auto"><div>
<h2>Get the app</h2><p>Pimo keeps focus simple: set a session, start the timer, and let everything else get out of the way.</p>
<div class="badges"><a href="https://apps.apple.com/us/app/pimo-focus-timer/id6765540289"><img src="img/pimo-2.png" alt="Download on the App Store"></a><a href="https://play.google.com/store/apps/details?id=com.azizalzamil.pimo"><img src="img/pimo-3.png" alt="Get it on Google Play"></a></div></div></section>
<h2>A look inside</h2><div class="shots">{"".join(f'<img src="img/pimo-{i}.png" alt="Pimo screenshot">' for i in (4,5,6,7))}</div>
<p>Questions or feedback: <a href="mailto:{E_}">{E_}</a> · <a href="pimo-privacy.html">Privacy Policy</a></p>'''))
page("kuwaitarchive",T+" - KuwaitArchive",proj("kuwaitarchive","$ cat kuwaitarchive.md","KuwaitArchive","A living digital archive of Kuwait’s urban evolution.",
[("Type","Personal initiative"),("Focus","Redevelopment &amp; urban change"),("Status","Offline, returning soon")],
'''<h2>Overview</h2><p>KuwaitArchive is a personal initiative to document the physical transformation of Kuwait, from redevelopment projects to forgotten areas and urban change over time.</p>
<p class="note"><b>NOTE:</b> <a href="http://kuwaitarchive.com">KuwaitArchive.com</a> is currently down and will return soon.</p>
<img class="wide" src="img/kuwaitarchive-1.png" alt="KuwaitArchive website">
<h2>Why I built this</h2><p>I’ve always been interested in how cities evolve, not just economically, but physically. KuwaitArchive started as a way to track and understand redevelopment patterns, infrastructure decisions, and the pace of change in Kuwait.</p>
<div class="gal"><img src="img/kuwaitarchive-2.png" alt="Tower and park"><img src="img/kuwaitarchive-3.png" alt="Souq at night"><img src="img/kuwaitarchive-4.png" alt="Abandoned boat"></div>
<h2>Then and next</h2><p>The archive pairs historical and forgotten locations with the future projects reshaping them.</p>
<img class="wide" src="img/kuwaitarchive-5.png" alt="Historical locations and future projects">'''))
page("arduino",T+" - Golden Arduino",proj("arduino","$ cat golden-arduino.md","Golden Arduino","A fully functional Arduino-compatible board, designed and built from scratch.",
[("Context","PCB design course"),("Tools","Altium Designer"),("MCU","ATmega")],
'''<section class="hero"><img src="img/arduino-1.png" alt="Assembled board" style="max-width:460px;margin:auto"><div>
<h2>Overview</h2><p>Built as part of a printed circuit board (PCB) design course, the goal was to apply proper schematic design, component placement, and signal integrity practices while replicating the functionality of a commercial Arduino board.</p></div></section>
<h2>Design</h2><p>The board was designed in Altium Designer and built around an ATmega microcontroller, similar to those used in standard Arduino boards. Supporting circuitry included voltage regulation, oscillators, capacitors, resistors, and header pins compatible with Arduino shields.</p>
<h3>Key design elements</h3><ul class="feat"><li>Low-dropout regulator converting 5V input to 3.3V</li><li>555 timer circuit producing a 500 Hz clock signal</li><li>Decoupling capacitors placed close to the microcontroller</li><li>Standard Arduino header layout for shield compatibility</li><li>Test points added for debugging and signal measurement</li></ul>
<div class="gal"><figure><img src="img/arduino-2.png" alt="Schematic"><figcaption>Schematic</figcaption></figure><figure><img src="img/arduino-3.png" alt="PCB layout"><figcaption>PCB layout</figcaption></figure></div>
<p>The design process required careful attention to component placement, routing, and grounding in order to minimize electrical noise and maintain signal integrity.</p>'''))
def policy(slug,name,date,intro,secs,tail=""):
    b=f'<h1 style="font-size:32px">Privacy Policy for {name}</h1><p>Effective date: {date}</p><p>{intro}</p>'
    for h,ps in secs:
        b+=f'<h3>{h}</h3>'+"".join(p if p.startswith("<") else f"<p>{p}</p>" for p in ps)
    page(slug,f"{T} - {name} Privacy Policy",b+f'<h3>Contact</h3><p>If you have any questions about this privacy policy, you can contact:</p><p><a href="mailto:{E_}">{E_}</a></p>',True)
policy("pimo-privacy","Pimo","March 2026",'Pimo ("the App") is a productivity timer designed to help users stay focused and manage work sessions. This privacy policy explains how information is handled when using the App.',[
("Information Collection",["Pimo does not collect, store, or transmit any personally identifiable information.","The App operates entirely on the user's device and does not require user accounts or registration."]),
("Usage Data",["Pimo may store basic usage information locally on the user's device to support app functionality. This may include:","<ul><li>focus session statistics</li><li>session history</li><li>application settings</li></ul>","This information is stored only on the user's device and is not transmitted to external servers."]),
("Third-Party Services",["Pimo may be distributed through third-party platforms such as the Apple App Store or Google Play Store. These platforms may collect information in accordance with their own privacy policies.","Please refer to their policies for more information."]),
("Data Security",["Because Pimo does not transmit or store user data externally, user information remains on the device and under the user's control."]),
("Children's Privacy",["Pimo does not knowingly collect personal information from children."]),
("Changes to This Privacy Policy",["This privacy policy may be updated in the future. Updates will be reflected on this page with a revised effective date."])])
policy("mantle-privacy","Mantle","December 4, 2026",'Mantle ("the app") is a personal organizer for routines, tasks, projects and goals, developed by Abdulaziz Alzamil ("I", "me"). This policy explains what the app does and does not do with your information.',[
("The short version",["Mantle keeps everything on your device. There are no accounts, no servers, no advertising and no analytics. I do not collect, receive, sell or share your personal information."]),
("Information stored in the app",["Everything you enter in Mantle (routines, tasks, projects, notes, goals, subtasks, dates and times, checklist progress, and your settings such as theme and language) is stored only in the app's private storage on your device. It is never sent to me or to any server I operate. I cannot see it.","If you delete the app, this data is deleted with it."]),
("Notifications",["Mantle can show reminders for routines, deadlines and a weekly review. These are scheduled and shown locally by your device. No notification content leaves your phone, and no push-notification service is used. You can turn reminders off in the app's Settings or in your device's system settings."]),
("Backups and transfers",["The Settings screen lets you export your data as a file, copy it to your clipboard, or import a backup file or clipboard text. These actions happen only when you choose them. Where an exported backup goes (for example email, cloud storage or AirDrop) is your decision, and it is then handled by the app or service you choose, under its own privacy policy. Mantle does not upload backups anywhere."]),
("Fonts and network use",["To display its typefaces, Mantle downloads font files from Google Fonts the first time they are needed, and keeps them on your device afterwards. As with any download from a web server, Google may receive technical information such as your IP address and device details as part of that request. Mantle does not send any of your content or personal data in these requests. Google's handling of that information is described in Google's privacy policy (policies.google.com/privacy). Apart from font downloads, Mantle does not use the internet."]),
("Permissions",["<ul><li>Notifications: to show the reminders you set up.</li><li>Internet access (Android): only to download fonts, as described above.</li><li>Files and clipboard: only when you export or import a backup.</li></ul>","Mantle does not request access to your contacts, location, camera, microphone, photos or calendar."]),
("Analytics, advertising and tracking",["Mantle contains no analytics, advertising, crash-reporting or tracking tools, and it does not track you across other apps or websites."]),
("Children's privacy",["Mantle is a general-purpose app and is not directed at children. Because it does not collect any personal information, it does not knowingly collect information from anyone, including children."]),
("Your choices and rights",["Because your data lives only on your device, you control it completely: you can view, edit, export or delete it inside the app, or remove everything by uninstalling the app. There is no data held by me to access, correct or delete."]),
("Changes to this policy",["If the app's behavior changes in a way that affects privacy (for example, if I add an optional sync feature), I will update this policy and the effective date above before the change is released."])])
open("index.html","w").write('<!DOCTYPE html><meta http-equiv="refresh" content="0;url=home.html">')
