# -*- coding: utf-8 -*-
"""English content, part A: categories, shared steps, stay permits."""

CAT_EN = {
 "izin-tinggal": ("Stay Permits", "Izin Tinggal · KITAS & KITAP", "Work, investor, family, retirement, student and remote-worker KITAS through to KITAP — from entry visa to the stay permit card in your hand."),
 "visa": ("Entry Visas", "Visa Masuk", "Visa on Arrival, single and multiple entry visit visas, business visas and visit-stay extensions."),
 "tka": ("Work Authorization", "Izin Kerja TKA", "RPTKA, work notification, DKP-TKA compensation fund, renewals and compliance for foreign workers."),
 "pendukung": ("Supporting Services", "Layanan Pendukung", "MERP, ERP, EPO, embassy visa services in Jakarta, plus legalization and supporting documents."),
 "lapor": ("Reporting & Citizenship", "Pelaporan & Kewarganegaraan", "Police report (STM), SKTT, presence report, birth registration, mixed marriage and naturalization."),
 "usaha": ("Business & Property", "Legalitas Usaha & Properti", "PT PMA, local PT, sole-proprietor PT, CV, foundations, business licensing (NIB/KBLI) and property for foreigners."),
 "luarnegeri": ("Outbound Visas", "Visa Luar Negeri", "Assistance with visas to the USA, Australia, UK, Japan, Korea, China, India, Europe and more."),
}

TAG_EN = {"Terpopuler": "Most popular", "Populer": "Popular", "Baru": "New"}

STEPS_STAY_EN = [
 ("Consultation & eligibility check", "We assess your purpose of stay, nationality, sponsor and passport validity to choose the visa or stay permit that is the most suitable and legally safe."),
 ("Document preparation & verification", "Your checklist is tailored to your case. Every document is checked for completeness, validity and consistency before filing to avoid rejection or re-submission."),
 ("Official filing", "Applications are filed through official channels (Immigration e-Visa, Ministry of Manpower systems and the local immigration office) by an experienced team."),
 ("Official fees & monitoring", "We guide you through official PNBP payments, monitor the file daily and handle any additional-data requests or biometrics appointments."),
 ("Issuance & handover", "Once your permit is issued we verify the card data, hand it over and brief you on reporting duties and renewal deadlines."),
]
STEPS_VISA_EN = [
 ("Travel-purpose consultation", "We pick the visa that matches your activities — tourism, business or repeat visits — so you never breach visa conditions."),
 ("Passport & document check", "We confirm passport validity, tickets, accommodation and supporting evidence are complete."),
 ("e-Visa application", "The application is filed through the official Immigration system and paid through official channels."),
 ("Approval & e-Visa issued", "You receive your e-Visa or approval. We re-check your name, passport number and validity."),
 ("Support after arrival", "Extensions, change of status or moving on to a stay permit can be handled without starting over."),
]
STEPS_DOC_EN = [
 ("Consultation & needs identification", "We confirm exactly which documents the destination agency requires, so you do not process anything unnecessary."),
 ("Collection & checking", "Base documents (passport, permit card, certificates, letters) are checked for authenticity and validity."),
 ("Filing with the competent agency", "The file is submitted to the competent agency according to service type and your place of residence."),
 ("Monitoring", "Status is tracked and any shortfalls are resolved quickly."),
 ("Delivery of results", "The finished document is handed over with a digital copy and a note of its validity."),
]
STEPS_COMPANY_EN = [
 ("Structure & KBLI consultation", "We help you choose the entity type, business activity (KBLI), capital and shareholding that fit your goals."),
 ("Founder data preparation", "Founder/shareholder, director and commissioner identities, address and capital are fixed and verified."),
 ("Deed of establishment & approval", "A notary drafts the deed, which is approved through the Ministry of Law's AHU Online."),
 ("Tax ID, NIB & licensing", "Registration of tax ID (NPWP), NIB via OSS-RBA, and business and operational licences according to risk level."),
 ("Post-establishment", "Company bank account, reporting duties (LKPM) and follow-up support such as investor or work KITAS."),
]
STEPS_MAP_EN = {"STAY": STEPS_STAY_EN, "VISA": STEPS_VISA_EN, "DOC": STEPS_DOC_EN, "COMPANY": STEPS_COMPANY_EN}

E = {}

E["itas-kerja-312"] = dict(
 name="Work KITAS (ITAS 312)", sub="KITAS Kerja · Working Stay Permit",
 short="Limited stay permit for foreign employees of Indonesian companies — handled end to end, from RPTKA to MERP.",
 intro=["Work KITAS (now officially ITAS — Izin Tinggal Terbatas) is the stay permit for foreign nationals who work lawfully in Indonesia. The official sequence is: RPTKA approval, work notification, DKP-TKA payment, e-Visa issuance (Limited Stay Visa index 312), arrival, then conversion to ITAS and MERP.",
        "The Limited Stay Visa (VITAS) is the entry permit, while ITAS is the permit to reside. Visaku handles the whole chain in one place so you do not have to shuttle between agencies."],
 facts=[("Validity","6 or 12 months for a new application; renewable according to the RPTKA"),
        ("Sponsor","An Indonesian company (PT / PT PMA / representative office) employing foreign workers"),
        ("Right to work","Yes — only in the position and company stated in the RPTKA"),
        ("Renewal","Yes, filed before the ITAS expires"),
        ("Estimated timeline","Approx. 3–6 weeks from complete documents, depending on RPTKA and immigration office"),
        ("Deliverables","RPTKA, notification, e-Visa 312, ITAS, MERP, police report (STM) & SKTT (12 months)")],
 who=["Professionals who will work for an Indonesian company","Foreign directors/commissioners who are salaried and hold operational roles","Expatriate specialists, consultants and managers","Companies that want to employ foreign workers legally and compliantly"],
 reqs=[("Company documents (sponsor)",["Deed of establishment & latest amendments with Ministry of Law approval","Tax ID (NPWP) and NIB / business licence","Organization chart & appointment letter of the Indonesian counterpart (TKI pendamping)","Foreign-worker request letter & proof of mandatory manpower reporting"]),
       ("Foreign worker documents",["Passport valid for at least 18 months","Diploma & competency certificates; at least 5 years of relevant experience","Passport photo with red/white background as required","CV and employment contract / appointment letter","Family card translated (if bringing family)"]),
       ("Payment proofs",["DKP-TKA payment proof (USD 100/month per foreign worker)","Official PNBP receipts for visa and stay permit"])],
 warn=["Human-resources (personnel) positions may not be filled by foreign workers.","ITAS is valid only for the position and company stated in the RPTKA — changing employer requires a new process.","Working on a visit visa is a violation and can lead to deportation and a re-entry ban."],
 faqs=[("What is the difference between KITAS and VITAS?","VITAS (Limited Stay Visa / e-Visa) is the entry permit. After arrival it is converted into ITAS (KITAS), the permit to reside while in Indonesia."),
       ("Can a Work KITAS be transferred to another employer?","No. ITAS is tied to the sponsor and position in the RPTKA. A new employer needs a new RPTKA and a new or amended stay-permit application."),
       ("Should I choose 6 or 12 months?","For long contracts we usually recommend 12 months as it is more efficient. Six months suits short assignments or probation periods.")],
 law="Law No. 6/2011 on Immigration · Government Regulation No. 34/2021 on Foreign Worker Use")

E["itas-investor"] = dict(
 name="Investor KITAS (ITAS 313 & 314)", sub="KITAS Investor · Investor Stay Permit",
 short="A 1- or 2-year stay permit for foreign shareholders and investors named in the company deed.",
 intro=["Limited Stay Visa indexes 313 and 314 are for foreign shareholders and investors. The difference is validity: 313 is for 1 year and 314 for 2 years. The key requirement is that the foreigner's name appears in the company's deed of establishment or amendment.",
        "Unlike a Work KITAS, the investor route needs no RPTKA, so it is simpler — but there is a restriction: investors monitor and manage their investment rather than working as salaried operational staff."],
 facts=[("Validity","12 months (313) or 24 months (314)"),("Sponsor","The company in which the applicant is a shareholder"),("Right to work","Limited to managing and supervising the investment; not salaried staff roles without an RPTKA"),("Renewal","Yes, with proof that the investment continues"),("Estimated timeline","Approx. 2–4 weeks from complete documents"),("Next step","Investor KITAP after the required consecutive stay")],
 who=["Shareholders of a PT PMA or a local company with foreign ownership","Foreign business founders who want to live in Indonesia","Investors who want to oversee their business and assets in person"],
 reqs=[("Applicant documents",["Passport valid at least 18 months (313) / 30 months (314)","Recent passport photo","Investment statement and activity plan"]),
       ("Company documents",["Deed of establishment & amendments naming the applicant","Ministry of Law approval, NPWP and NIB of the company","Company bank statements for the last 3 months with a minimum balance equivalent to USD 1,500"]),
       ("Supporting documents",["Proof of paid-up capital / shareholding","Official PNBP receipts for visa and stay permit","Police report (STM) & SKTT for 12 months and above"])],
 warn=["The applicant's name must appear in the deed; amend the deed first if it does not.","The company must be active and report its investment activity (LKPM)."],
 faqs=[("What is the difference between 313 and 314?","313 gives 1 year of stay and 314 gives 2 years. Both are converted into ITAS after arrival."),
       ("Can an investor also be a director?","Yes, as registered director or commissioner. But if you draw a salary and perform employee functions, consider the Work KITAS route to avoid breaching regulations."),
       ("What if I do not have a company yet?","We can set up a PT PMA first and then continue to the Investor ITAS application in one package.")],
 law="Law No. 6/2011 · Law No. 25/2007 on Investment")

E["itas-penyatuan-keluarga-317"] = dict(
 name="Family Reunification KITAS (ITAS 317)", sub="KITAS Penyatuan Keluarga · Family Stay Permit",
 short="Stay permit for spouses of Indonesian citizens, spouses of ITAS/ITAP holders and their children — new and renewal.",
 intro=["VITAS 317 is granted to foreigners legally married to an Indonesian citizen, foreigners accompanying a spouse who holds ITAS or ITAP, and children under 18 who are unmarried. After entry, the VITAS is converted into a Family Reunification ITAS.",
        "For spouses of Indonesian citizens this route is also the gateway to KITAP after meeting the required consecutive stay."],
 facts=[("Validity","6 or 12 months; 12-month renewals"),("Sponsor","Indonesian spouse or ITAS/ITAP-holding spouse"),("Right to work","Not automatic — a work permit needs a separate RPTKA"),("Renewal","Yes"),("Estimated timeline","Approx. 2–4 weeks from complete documents"),("Next step","KITAP for mixed marriage")],
 who=["Foreigners married to Indonesian citizens","Spouses and children of ITAS/ITAP holders","Children of mixed marriages under 18"],
 reqs=[("Applicant documents",["Passport valid at least 18 months","Marriage certificate legalized and translated","Recent passport photo","Legalized birth certificate of the child (if the child joins)"]),
       ("Sponsor documents",["ID card & family card of the Indonesian sponsor, or sponsor's ITAS/ITAP","Sponsorship statement letter","Sponsor's tax ID and proof of financial capacity"]),
       ("Supporting documents",["Family card translated into English/Indonesian","Police report (STM) & SKTT for 12 months","PNBP receipts"])],
 warn=["A foreign marriage certificate must be legalized and registered so it is valid in Indonesia.","A family ITAS does not automatically allow work."],
 faqs=[("Must the Indonesian spouse be the sponsor?","Yes. The Indonesian citizen acts as guarantor, attaching ID card, family card and a sponsorship statement."),
       ("When can I apply for KITAP?","Generally after holding a family ITAS for the consecutive period set by regulation. We will calculate your eligibility personally."),
       ("What about a child born in Indonesia?","The child's birth registration and stay permit can be handled; see Birth Registration and Mixed Marriage services.")],
 law="Law No. 6/2011 · Law No. 12/2006 on Citizenship")

E["itas-lansia"] = dict(
 name="Retirement KITAS (55+)", sub="KITAS Lansia · Retirement Stay Permit",
 short="Stay permit for foreign nationals aged 55 and above who wish to retire in Indonesia.",
 intro=["The retirement visa and stay permit is granted to elderly foreign tourists aged at least 55. Holders may not work or run a business, but can settle long term subject to pension income, accommodation and insurance requirements.",
        "Financial and housing requirements depend on where you live, so early planning helps."],
 facts=[("Minimum age","55 years (spouse may accompany)"),("Validity","Generally 1 year, renewable"),("Right to work","No. Business activity or employment is prohibited"),("Pension funds","Statement of at least USD 1,500 per month from a pension fund/bank"),("Estimated timeline","Approx. 3–5 weeks from complete documents"),("Sponsor","Designated travel agent / sponsor")],
 who=["Foreign retirees who want to settle in Bali, Jakarta or other cities","Spouses accompanying the retirement-permit holder"],
 reqs=[("Applicant documents",["Complete identity & passport valid at least 18 months","4 passport photos, 4×6 cm","Curriculum vitae","Statement of no business activity / employment","Statement that an Indonesian domestic helper will be used"]),
       ("Financial & housing proof",["Pension/bank statement of at least USD 1,500 per month","Accommodation purchase of at least USD 35,000 or monthly rent (DKI Jakarta, Bandung, Bali: ≥ USD 500; other Java cities, Batam, Medan: ≥ USD 300; elsewhere: ≥ USD 200)"]),
       ("Insurance & other",["Health, death and third-party civil liability insurance","Sponsor letter from the designated travel agent","Marriage certificate when accompanying a spouse"])],
 warn=["Working or running a business on a retirement permit is a violation.","Rent/purchase value must be provable by contract and payment."],
 faqs=[("May a retiree freelance?","No. The retirement permit prohibits business activity and working for income in Indonesia."),
       ("Can a spouse under 55 accompany me?","Yes, a spouse can accompany the holder by attaching the marriage certificate and a valid travel document."),
       ("What about the Second Home Visa?","The Second Home Visa is a longer-term alternative with no specific age limit; see its page for a comparison.")],
 law="Ministerial Decree M.04-IZ.01.02/1998 · Director-General Decree F.492-UM.01.10/2002")

E["itas-pelajar"] = dict(
 name="Student KITAS", sub="KITAS Pelajar · Student Stay Permit",
 short="Stay permit for foreign students enrolled at recognized institutions in Indonesia.",
 intro=["The Student ITAS is granted to foreigners pursuing formal education or language/culture programmes at a registered institution. The institution acts as sponsor and issues an official acceptance letter.",
        "This permit is not a work permit; income-generating activity requires separate rules."],
 facts=[("Validity","Follows the study duration; usually 6–12 months per period, renewed each semester/year"),("Sponsor","Registered university / educational institution"),("Right to work","No"),("Renewal","Yes, while student status remains active"),("Estimated timeline","Approx. 2–4 weeks from complete documents"),("Family","Companions may join under conditions")],
 who=["Foreign undergraduate, master's and doctoral students","Exchange and scholarship participants","Participants of Indonesian-language courses at official institutions"],
 reqs=[("Applicant documents",["Passport valid at least 18 months","Recent photo","Latest diploma and transcript","Proof of finances / scholarship"]),
       ("Institution documents",["Acceptance letter","Sponsorship letter from the institution","Institution's operating licence","Recommendation from the education/religious ministry if needed"]),
       ("Supporting",["Health insurance","PNBP receipts"])],
 warn=["Changing campus or study programme must be reported so the stay permit remains valid."],
 faqs=[("May foreign students do internships?","Internships are specially regulated; please consult us on the activity and sponsor so it complies with your permit."),
       ("How long is a Student ITAS valid?","It follows the study period, set per term; renewals are filed before expiry.")],
 law="Law No. 6/2011 on Immigration")

E["itas-repatriasi-318"] = dict(
 name="Repatriation KITAS (ITAS 318)", sub="KITAS Repatriasi",
 short="Stay permit for former Indonesian citizens and descendants who return to live in Indonesia.",
 intro=["VITAS 318 is for former Indonesian citizens, or foreigners who were once Indonesian, who wish to live in Indonesia again. It is also relevant to descendants of Indonesians who need a legal basis for a stay permit.",
        "We help trace citizenship-origin documents so your application has a strong foundation."],
 facts=[("Validity","As regulated; usually 6–12 months, renewable"),("Sponsor","Indonesian family / valid guarantor"),("Right to work","Not automatic"),("Estimated timeline","Approx. 3–5 weeks due to citizenship-document verification")],
 who=["Former Indonesians who lost citizenship through marriage or foreign naturalization","Descendants of Indonesians who want to settle"],
 reqs=[("Documents",["Passport valid at least 18 months","Proof of former Indonesian status (old passport/ID/certificate)","Guarantor statement and family card of relatives in Indonesia","Photo and PNBP receipts"])],
 warn=["Proof of former Indonesian status is mandatory; we help trace records."],
 faqs=[("Is repatriation the same as regaining Indonesian citizenship?","No. This is a stay permit. Regaining citizenship follows a separate process (see Naturalization).")],
 law="Law No. 6/2011 · Law No. 12/2006")

E["itas-pelatihan-penelitian"] = dict(
 name="Research, Training & Religious KITAS", sub="KITAS Penelitian, Pelatihan & Rohaniawan",
 short="Stay permit for researchers, trainees and clergy temporarily assigned in Indonesia.",
 intro=["This category covers foreigners conducting authorized research, attending structured training or carrying out religious duties through a sponsoring institution.",
        "Foreign research requires approval from the competent institution before the visa is filed."],
 facts=[("Validity","Matches the activity period; usually 6–12 months"),("Sponsor","Research institution / training provider / religious body"),("Right to work","Limited to the approved activity"),("Estimated timeline","Approx. 3–6 weeks depending on research permit")],
 who=["Researchers & visiting lecturers","Official trainees/interns","Clergy and missionaries as regulated"],
 reqs=[("Documents",["Passport valid at least 18 months","Research permit / training programme / clergy appointment letter","Institution sponsor letter","CV, activity proposal, photo, PNBP receipts"])],
 warn=["Activities outside the approved purpose may void the permit."],
 faqs=[("Is the research permit processed separately?","Yes. Foreign research generally requires a permit from the competent institution; we help prepare the proposal and coordination.")],
 law="Law No. 6/2011")

E["itas-remote-worker"] = dict(
 name="Remote Worker / Digital Nomad Visa & ITAS (E33G)", sub="Visa & ITAS Remote Worker",
 short="Residence visa for remote professionals working for companies or clients outside Indonesia.",
 intro=["The Remote Worker Visa (E33G) lets foreign professionals live in Indonesia while working for employers outside the country. Overseas income can be proven through contracts and bank statements.",
        "The visa does not allow working for Indonesian entities or serving local customers."],
 facts=[("Validity","Generally 1 year, renewable"),("Income","Proof of income of about USD 60,000 per year (confirm current figure)"),("Right to work","Only for employers/clients outside Indonesia"),("Insurance","International health insurance required"),("Estimated timeline","Approx. 1–3 weeks from complete documents")],
 who=["Remote freelancers, developers, designers and consultants","Employees of overseas companies working remotely"],
 reqs=[("Documents",["Passport valid at least 12 months","Employment contract / proof of overseas clients","Bank statements & proof of income","Health insurance","Tax certificate or foreign income statement"])],
 warn=["You may not receive salary from an Indonesian entity on this visa.","Monetary thresholds may change — we verify before filing."],
 faqs=[("Is foreign income taxed in Indonesia?","Tax treatment depends on your tax-subject status and current policy. Consult a tax adviser; we can recommend partners.")],
 law="Immigration rules on special limited-stay visas (E33G)")

E["itas-second-home"] = dict(
 name="Second Home Visa (E33E)", sub="Second Home Visa",
 short="Long-term 5- or 10-year stay permit based on funds or assets, with no obligation to work.",
 intro=["The Second Home Visa is for foreigners who want to make Indonesia a second home long term. The main requirement is proof of funds (deposit) or assets of a certain amount, plus health insurance.",
        "Holders can stay longer with a single application, without annual renewals."],
 facts=[("Validity","5 or 10 years"),("Funds requirement","Generally a deposit of around Rp2 billion (confirm current figure)"),("Right to work","No"),("Estimated timeline","Approx. 2–4 weeks from complete documents")],
 who=["Retirees or asset owners who want to settle for the long term","Expat families who want long-term certainty"],
 reqs=[("Documents",["Passport valid at least 36 months","Proof of deposit/assets as required","Health insurance","Statement of no employment","Photo and personal data"])],
 warn=["Deposit amounts and bank conditions change with policy — verify before depositing funds."],
 faqs=[("Can the deposit be withdrawn?","Holding conditions follow bank and immigration regulations. We explain the details during consultation.")],
 law="Immigration rules on special visas & stay permits")

E["golden-visa"] = dict(
 name="Indonesia Golden Visa", sub="Golden Visa",
 short="5–10 year residence visa for investors, global talent and professionals with high economic contribution.",
 intro=["The Golden Visa gives long-term residence to individuals or corporations who invest or contribute significantly to Indonesia's economy, including investors, company directors and global talent.",
        "Investment thresholds and qualifying routes vary by category. We help determine the most relevant route and prepare supporting documents."],
 facts=[("Validity","5 or 10 years"),("Categories","Individual investor, corporate investor, director/commissioner, global talent"),("Right to work","According to category and accompanying permits"),("Estimated timeline","Approx. 3–6 weeks from complete documents")],
 who=["High-value investors","Foreign directors/commissioners who invest","Global professionals and talent"],
 reqs=[("Documents",["Passport valid at least 36 months","Proof of investment / fund placement","Company documents and ownership structure","Statement of activities and investment plan","Health insurance"])],
 warn=["Investment thresholds are official rules that change over time — confirm before committing capital."],
 faqs=[("What is the difference between Golden Visa and Second Home Visa?","The Golden Visa is based on investment or economic contribution, while the Second Home Visa is based on funds or assets to live without working.")],
 law="Immigration rules on special visas & stay permits")

E["perpanjangan-itas"] = dict(
 name="KITAS / ITAS Renewal", sub="Perpanjangan KITAS",
 short="Renew your limited stay permit on time to avoid overstay and fines.",
 intro=["ITAS renewal must be filed before the permit expires. We set reminders, check data consistency and prepare renewal documents including MERP and related reporting.",
        "Late filing can incur a Rp1,000,000 per-day overstay charge and may lead to deportation and a re-entry ban."],
 facts=[("Filing time","Before ITAS expires (we recommend ≥ 30 days ahead)"),("Validity","According to the ITAS type (6/12 months or more)"),("Estimated timeline","Approx. 5–10 working days from complete documents"),("Overstay","Rp1,000,000 per day")],
 who=["Holders of work, investor, family, retirement and student ITAS that is about to expire"],
 reqs=[("General documents",["Original passport and current ITAS card","Valid MERP","Updated sponsorship/guarantee letter","Sponsor tax ID & documents","PNBP renewal receipt"]),
       ("Work-specific",["Valid RPTKA & notification","DKP-TKA payment proof"]),
       ("Family/investor-specific",["Marriage certificate/family card if needed","Proof the investment is still running"])],
 warn=["Do not wait until the last day — biometrics appointment slots can fill up.","Changes to passport, family status or position must be reported before renewal."],
 faqs=[("May I leave Indonesia while renewal is processed?","Better not, until the new ITAS is issued or without confirmation, as it may affect the process and re-entry.")],
 law="Law No. 6/2011 Article 78 (overstay sanctions)")

E["alih-status-izin-tinggal"] = dict(
 name="Change of Stay Permit Status", sub="Alih Status Izin Tinggal",
 short="Change from a visit permit to ITAS, or from ITAS to ITAP, without leaving the country when eligible.",
 intro=["Change of status allows your type of stay permit to change when your purpose of stay changes — for example from visit to ITAS, between ITAS types, or from ITAS to ITAP. Not every change is permitted and each must meet the rules.",
        "We map your legal options, prepare documents and file the change at the immigration office."],
 facts=[("Common routes","Visit → ITAS · ITAS → another ITAS · ITAS → ITAP"),("Estimated timeline","Approx. 2–6 weeks depending on the type of change"),("Main condition","Current stay permit still valid and meeting the new type's qualifications")],
 who=["Foreigners whose purpose of stay changes (work → family, visit → investor, etc.)","ITAS holders who qualify for ITAP"],
 reqs=[("Documents",["Passport and current stay permit","Base documents for the new permit type (e.g. marriage certificate, company deed, RPTKA)","New sponsor guarantee letter","PNBP receipts"])],
 warn=["File before the stay permit expires; an expired permit cannot be converted."],
 faqs=[("Can every visa type be converted?","No. Authority and conditions are set by regulation. We offer a free preliminary assessment.")],
 law="Law No. 6/2011, Stay Permit chapter")

E["kitap"] = dict(
 name="KITAP — Permanent Stay Permit", sub="Kartu Izin Tinggal Tetap",
 short="A 5-year renewable permanent stay permit — for investors, families and eligible ITAS holders.",
 intro=["KITAP (ITAP) is a permanent stay permit for foreigners who meet certain requirements, such as ITAS holders who have lived in Indonesia for the set period, spouses of Indonesian citizens, or certain investors. KITAP is valid for 5 years and renewable.",
        "KITAP is not citizenship, but it gives long-term certainty and more freedom than ITAS."],
 facts=[("Validity","5 years, renewable"),("Routes","Investor · Family reunification/mixed marriage · Status change from ITAS"),("Estimated timeline","Approx. 4–8 weeks from complete documents"),("Compared with ITAS","No annual renewal; more stable long term")],
 who=["ITAS holders who meet the consecutive stay requirement","Spouses of Indonesian citizens and children of mixed marriages","Investors with a stable running business"],
 reqs=[("Documents",["Passport and valid ITAS","Proof of consecutive stay","Base documents for the route (marriage certificate / investment documents / RPTKA)","Sponsor/guarantor statement","Tax ID, SKTT, STM and PNBP receipts"])],
 warn=["Required stay differs per route — do not apply before you qualify.","Reporting and renewal obligations still apply."],
 faqs=[("Is KITAP the same as becoming Indonesian?","No. KITAP is a permanent stay permit. Citizenship is only through naturalization or routes under the Citizenship Law.")],
 law="Law No. 6/2011 · Government Regulation No. 31/2013")

E["penggantian-kartu-itas"] = dict(
 name="Replacement of Lost or Damaged ITAS/ITAP Card", sub="Penggantian Kartu ITAS/ITAP",
 short="Help reporting and replacing a stay-permit card that is lost, damaged or contains errors.",
 intro=["A lost or damaged stay-permit card must be reported and replaced promptly. The process involves a police loss report and a replacement application at the immigration office.",
        "We prepare all documents and accompany you until the replacement card is issued."],
 facts=[("Estimated timeline","Approx. 5–10 working days"),("Initial requirement","Police loss report (if lost)")],
 who=["ITAS/ITAP holders whose card is lost, damaged or has data errors"],
 reqs=[("Documents",["Police loss report (if lost)","Passport and copy of ITAS/ITAP","Recent photo","PNBP replacement receipt"])],
 warn=["Use an official copy for urgent matters; do not travel abroad before the replacement is issued."],
 faqs=[("Am I still allowed to stay when my card is lost?","Your stay status remains valid, but report and replace it promptly to avoid trouble during inspections.")],
 law="Law No. 6/2011")

E["pindah-sponsor"] = dict(
 name="Change of Sponsor", sub="Perubahan Penjamin (Pindah Sponsor)",
 short="Lawfully transfer your ITAS sponsor to another company or party without leaving Indonesia.",
 intro=["When a foreign national changes employer or guarantor, the stay permit must be adjusted. The process covers approval of the new position, RPTKA/notification and a change of guarantor at the immigration office.",
        "We ensure a smooth transition with no gap so your stay status remains valid."],
 facts=[("Estimated timeline","Approx. 3–6 weeks from complete documents"),("Main condition","Stay permit still valid and the new sponsor meets requirements")],
 who=["Foreign employees changing companies","Investors/family members changing guarantors"],
 reqs=[("Documents",["Passport and current ITAS","Resignation letter / release by previous guarantor","New RPTKA & notification (work route)","New sponsor company documents","PNBP receipts"])],
 warn=["Do not start work at the new company before the new permit is issued."],
 faqs=[("Can it be done without leaving the country?","In many cases yes, depending on permit type and remaining validity. We do a preliminary assessment.")],
 law="Law No. 6/2011 · Government Regulation No. 34/2021")
