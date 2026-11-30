# -*- coding: utf-8 -*-
"""English content, part B: visas, TKA, supporting, reporting, business, outbound."""
from data_en_a import E

E["visa-on-arrival"] = dict(
 name="Visa on Arrival (VOA)", sub="Visa on Arrival",
 short="Visa issued on arrival for eligible nationalities — 30-day stays, extendable once.",
 intro=["VOA is issued on arrival at the immigration checkpoint to citizens of countries designated by regulation. It is valid for 30 days and can be extended once for another 30 days.",
        "You can also buy VOA electronically before departure to skip queues. We handle VOA extensions without a trip to the immigration office."],
 facts=[("Validity","30 days + 1 extension of 30 days"),("Official fee","Rp500,000 (confirm current rate)"),("Purpose","Tourism, short visits, light business"),("Right to work","No")],
 who=["Tourists from VOA-eligible countries","Travelers who want to extend their VOA in-country"],
 reqs=[("Documents",["Passport valid at least 6 months from arrival","Return / onward ticket","Proof of accommodation","Proof of sufficient funds"])],
 warn=["VOA cannot be converted to ITAS without meeting the requirements.","Overstay is charged Rp1,000,000 per day."],
 faqs=[("Can VOA be used for business?","VOA is for short visits; ongoing business activity needs a suitable visa and stay permit."),("How many times can VOA be extended?","Once, for an additional 30 days.")],
 law="Ministerial regulation on Visa-Free Visits & VOA")

E["visa-kunjungan-211"] = dict(
 name="Single Entry Visit Visa (211 / C1)", sub="Visa Kunjungan Single Entry",
 short="A single-trip visit visa valid for 60 days, extendable up to 4 × 30 days.",
 intro=["The single entry visit visa (index 211, now also known as C1) is for tourism, social-cultural visits, family visits and certain duties. It is valid for 60 days from entry and can be extended four times, 30 days each.",
        "This visa often serves as the starting point before a change of status or an ITAS application."],
 facts=[("Validity","60 days; 4 extensions of 30 days"),("Purpose","Tourism, social-cultural, family, light business"),("Right to work","No"),("Estimated timeline","Approx. 3–7 working days from complete documents")],
 who=["Tourists planning stays beyond 30 days","Relatives visiting Indonesian citizens/ITAS holders","Future ITAS holders entering first"],
 reqs=[("Documents",["Passport valid at least 6–18 months","Recent photo","Return/onward ticket","Sponsor letter if required","Proof of funds and accommodation"])],
 warn=["Avoid working or earning money; use the visa that matches your activity."],
 faqs=[("Can a visit visa become a KITAS?","In certain conditions a change of status is possible; we assess your legal options first.")],
 law="Law No. 6/2011 · Visit visa regulations")

E["visa-bisnis-c2"] = dict(
 name="Business Visa (Single Entry · C2)", sub="Visa Bisnis",
 short="Business visa for meetings, negotiations, surveys and non-work trade activity, valid 30 days.",
 intro=["The business visa is used by foreigners attending meetings, negotiating, visiting factories or doing other business activity without working for an Indonesian company. Single entry is valid for 30 days and can be extended as permitted.",
        "Choosing a business visa correctly avoids breaches when your activity is not employment."],
 facts=[("Validity","30 days (extendable as permitted)"),("Purpose","Meetings, negotiations, surveys, business visits"),("Right to work","No — non-work business activity only"),("Estimated timeline","Approx. 3–7 working days")],
 who=["Foreign business people attending meetings or exhibitions","Prospective investors surveying business locations"],
 reqs=[("Documents",["Passport valid at least 6 months","Invitation letter from an Indonesian company","Inviting company's documents","Ticket & itinerary"])],
 warn=["Operational work on a business visa is a violation and can result in deportation."],
 faqs=[("May a business visa be used for teaching or working?","No. Working requires an RPTKA and a Work ITAS.")],
 law="Law No. 6/2011")

E["visa-multiple-212"] = dict(
 name="Multiple Entry Visit Visa (212 / D1)", sub="Visa Kunjungan Multiple Entry",
 short="Multiple-trip visit visa; each visit up to 60 days, visa validity of 1–5 years.",
 intro=["The multiple entry visa (index 212, now D1) allows repeated entry and exit during the visa validity, with a stay of up to 60 days per visit. Suitable for business travelers or frequent visitors to Indonesia.",
        "This visa cannot be extended and gives no right to work."],
 facts=[("Validity","Up to 1 year (certain categories up to 5 years)"),("Stay per visit","Maximum 60 days"),("Extension","Cannot be extended"),("Right to work","No")],
 who=["Business people who visit Indonesia often","Families living across countries"],
 reqs=[("Documents",["Passport valid at least 18 months","Sponsor/invitation letter","Proof of funds & travel history","Photo"])],
 warn=["Overstay on each visit is still fined; recount the 60 days at every entry."],
 faqs=[("Can I extend my stay during a visit?","No. A multiple entry visa cannot be extended; if you need a longer stay consider ITAS.")],
 law="Law No. 6/2011")

E["perpanjangan-visa-kunjungan"] = dict(
 name="Visit Visa & VOA Extension", sub="Perpanjangan Visa Kunjungan & VOA",
 short="Extend your visit stay in 30-day periods without queuing at the immigration office.",
 intro=["We handle visit-stay extensions (from VOA and 211 visit visas), including online registration, payment and biometrics sessions.",
        "Each extension period is 30 days, so dates must be managed carefully."],
 facts=[("Per extension","30 days"),("Limit","VOA: 1× · 211 visa: up to 4×"),("Estimated timeline","Approx. 3–5 working days")],
 who=["Tourists who want to stay longer","Future ITAS holders waiting for processing"],
 reqs=[("Documents",["Original passport and e-Visa/VOA sticker","Exit ticket from Indonesia","Photo if requested","PNBP receipt"])],
 warn=["File at least a few days before the permit ends."],
 faqs=[("Can I extend beyond the limit?","No. If your stay runs out, apply for a change of status or leave Indonesia.")],
 law="Law No. 6/2011")

E["rptka"] = dict(
 name="RPTKA Approval", sub="Pengesahan RPTKA · Expatriate Manpower Utilization Plan",
 short="The Foreign Manpower Utilization Plan — the first mandatory document before hiring a foreigner.",
 intro=["RPTKA is the foreign-worker utilization plan approved by the Ministry of Manpower through the TKA Online system. It sets the position, number of foreign workers, location and duration of use.",
        "Without a valid RPTKA, work visas and ITAS cannot be filed. We help draft a realistic RPTKA that complies with regulations."],
 facts=[("Issuer","Ministry of Manpower (TKA Online)"),("Validity","According to the plan; renewable"),("Estimated timeline","Approx. 3–7 working days after complete documents"),("Key conditions","Allowed position, worker qualifications and an Indonesian counterpart")],
 who=["Companies that will employ foreigners","Employers renewing or amending an RPTKA"],
 reqs=[("Company documents",["Deed of establishment & Ministry approval","Tax ID & NIB/business licence","Organization chart & justification for foreign worker","Appointment letter of the Indonesian counterpart","Mandatory manpower report"]),
       ("Foreign worker documents",["Passport, diploma, competency certificates","Proof of ≥ 5 years of relevant experience","CV and photo"])],
 steps=[("Position & qualification consultation","We check whether the position is open to foreigners and whether education and experience qualify."),
        ("RPTKA document drafting","Preparing company data, worker data and technology-transfer/counterpart plans."),
        ("Filing in TKA Online","Filing is done through the company account in the official system."),
        ("Verification & approval","We track status and respond to officer notes."),
        ("Proceed to notification & visa","After the RPTKA is approved, the process continues to notification, DKP-TKA and e-Visa.")],
 warn=["Human-resources (personnel) positions may not be filled by foreign workers.","RPTKA data must match company documents and the employment contract."],
 faqs=[("Can every position be filled by a foreigner?","No. Some positions are prohibited and quotas apply. We check eligibility before filing."),("Is RPTKA different from IMTA?","IMTA is the old term. The current mechanism is RPTKA plus work notification.")],
 law="Government Regulation No. 34/2021 on Foreign Worker Use")

E["notifikasi-dkp-tka"] = dict(
 name="Foreign Worker Notification & DKP-TKA", sub="Notifikasi Penggunaan TKA & DKP-TKA",
 short="Foreign worker notification (replacing IMTA) and DKP-TKA payment of USD 100 per month per worker.",
 intro=["After the RPTKA is approved, the company submits the foreign-worker notification and pays the Foreign Worker Compensation Fund (DKP-TKA, formerly DPKK) of USD 100 per month per worker for the period of use.",
        "Proof of notification and DKP-TKA is a key document for issuing the 312 e-Visa and ITAS."],
 facts=[("DKP-TKA amount","USD 100 per month per foreign worker"),("Issuer","Ministry of Manpower (TKA Online) · paying bank"),("Estimated timeline","Approx. 1–3 working days after RPTKA approval")],
 who=["Companies that have obtained an RPTKA"],
 reqs=[("Documents",["Approved RPTKA","Foreign worker data & company documents","DKP-TKA payment proof"])],
 warn=["DKP-TKA is paid for the period of use — wrong amounts delay the visa."],
 faqs=[("Can DKP-TKA be refunded if the worker does not come?","Refund rules are specific; we help review your case.")],
 law="Government Regulation No. 34/2021 · Ministry of Manpower regulation on DKP-TKA")

E["perpanjangan-rptka"] = dict(
 name="RPTKA Renewal & Amendment", sub="Perpanjangan & Perubahan RPTKA",
 short="Renew an RPTKA or change position/location/headcount to stay compliant.",
 intro=["If a contract is extended or the position changes, the RPTKA must be renewed or amended before it expires. We manage the RPTKA renewal timeline so it stays in sync with ITAS renewal.",
        "A late RPTKA directly affects the stay permit."],
 facts=[("Estimated timeline","Approx. 3–7 working days"),("When to file","Before the RPTKA expires")],
 who=["Companies whose foreign workers will be extended or change roles"],
 reqs=[("Documents",["Previous RPTKA","Employment contract/extension","Technology-transfer implementation report","DKP-TKA renewal payment proof"])],
 warn=["A position change must be approved before the worker takes on the new duties."],
 faqs=[("Can an RPTKA be renewed without the worker leaving the country?","Yes, renewal is done in-country while the ITAS remains valid.")],
 law="Government Regulation No. 34/2021")

E["kepatuhan-tka"] = dict(
 name="TKA Compliance: Reporting, Counterparts & Training", sub="Kepatuhan TKA",
 short="Compliance audit and support for companies employing foreigners.",
 intro=["Companies using foreign workers must implement technology transfer, appoint Indonesian counterparts, provide training and report foreign worker use periodically.",
        "We perform a thorough compliance check and help with reporting so the company avoids administrative sanctions."],
 facts=[("Output","Compliance report & improvement recommendations"),("Main obligations","Counterpart, training, reporting, timely DKP-TKA")],
 who=["HR and legal teams at companies employing foreigners","Companies facing manpower or immigration inspection"],
 reqs=[("Documents",["Active RPTKA & notification","Foreign worker employment contracts","Proof of training & counterpart appointment","Latest foreign worker usage report"])],
 warn=["Violations can lead to RPTKA revocation and deportation of the worker."],
 faqs=[("How often is foreign worker use reported?","As regulated, and it can differ per agency; we build a compliance calendar for your company.")],
 law="Government Regulation No. 34/2021 · Law No. 13/2003")

E["merp"] = dict(
 name="Multiple Exit Re-entry Permit (MERP)", sub="MERP",
 short="Leave and re-enter Indonesia repeatedly during your ITAS without losing your stay permit.",
 intro=["MERP lets ITAS holders exit and re-enter Indonesia repeatedly during the permit's validity. Without MERP, leaving Indonesia can make the ITAS invalid.",
        "MERP is usually issued together with the ITAS and must be renewed along with ITAS renewal."],
 facts=[("Validity","Same as the ITAS validity"),("Function","Repeated exit-entry without cancelling the ITAS"),("Estimated timeline","Approx. 3–5 working days")],
 who=["ITAS holders who travel often","Expat families"],
 reqs=[("Documents",["Passport and valid ITAS","Photo","MERP PNBP receipt"])],
 warn=["Do not travel before the MERP is issued."],
 faqs=[("Is MERP automatically included in the ITAS?","No. Make sure you have it before leaving the country.")],
 law="Law No. 6/2011")

E["erp"] = dict(
 name="Exit Re-entry Permit (ERP)", sub="ERP",
 short="A single exit-and-return permit during the ITAS validity.",
 intro=["ERP grants a single exit and re-entry for ITAS holders. Suitable for a one-off trip and cheaper than MERP.",
        "ERP is valid during the ITAS and covers only one exit-entry cycle."],
 facts=[("Validity","Same as ITAS · one trip"),("Estimated timeline","Approx. 3–5 working days")],
 who=["ITAS holders who will travel only once"],
 reqs=[("Documents",["Passport and ITAS","Photo","ERP PNBP receipt"])],
 warn=["For further trips you need another ERP/MERP."],
 faqs=[("What is the difference between ERP and MERP?","ERP covers one exit-entry; MERP covers many.")],
 law="Law No. 6/2011")

E["epo"] = dict(
 name="Exit Permit Only (EPO)", sub="EPO",
 short="Permanent exit permit when an ITAS ends or a contract finishes — closes your stay permit properly.",
 intro=["EPO is required for ITAS holders who leave Indonesia permanently or whose employment contract ends. EPO deactivates the ITAS and prevents administrative problems in future.",
        "With a correct EPO, a foreigner avoids adverse records and can return with a clean status."],
 facts=[("Function","Permanent exit & ITAS deactivation"),("Estimated timeline","Approx. 3–7 working days")],
 who=["ITAS holders whose contract has ended or who relocate abroad"],
 reqs=[("Documents",["Passport and ITAS","Termination/completion letter","EPO PNBP receipt","Report of sponsor termination"])],
 warn=["Not obtaining an EPO may result in unfavorable records when you re-enter."],
 faqs=[("Do I need an EPO if my ITAS expires naturally?","If the permit expires and you leave properly before it ends, usually not; consult us on your case.")],
 law="Law No. 6/2011")

E["service-visa-embassy"] = dict(
 name="Embassy Visa Services in Jakarta", sub="Layanan Visa Kedutaan di Jakarta",
 short="Assistance applying for visas at foreign embassies and consulates based in Jakarta.",
 intro=["We help Indonesians and foreigners obtain visas to other countries through embassies in Jakarta: form completion, interview scheduling, translation and document assistance.",
        "This service suits those who want to save time and reduce refusal risk caused by incomplete documents."],
 facts=[("Services","Application, appointments, documents & translation"),("Estimate","Depends on embassy policy")],
 who=["Indonesian citizens traveling abroad","Foreigners needing visas to other countries from Jakarta"],
 reqs=[("Documents",["Passport & photo meeting standards","Proof of funds, employment and travel purpose","Sponsor/invitation documents"])],
 steps=None,
 warn=["Each embassy has its own rules; the final decision rests with the embassy."],
 faqs=[("Is visa approval guaranteed?","No. The decision is entirely the embassy's; we make your documents as strong as possible.")],
 law="Individual embassy rules")

E["dokumen-lainnya"] = dict(
 name="Legalization, Translation & Supporting Documents", sub="Legalisasi, Penerjemahan & Dokumen Pendukung",
 short="Legalization, apostille, sworn translation and supporting letters for immigration and legal use.",
 intro=["Many stay-permit applications need documents that are legalized or translated by a sworn translator — for example marriage certificates, birth certificates, diplomas and certificates of status.",
        "We provide a single point for legalization (Ministry of Law, Foreign Affairs, embassies), apostille and translation so your documents are accepted by the destination agency."],
 facts=[("Services","Legalization, apostille, sworn translation, power of attorney"),("Estimate","Approx. 3–10 working days depending on document")],
 who=["ITAS/KITAP applicants with documents from abroad","Spouses of Indonesians with foreign marriage certificates"],
 reqs=[("Documents",["Original document to be legalized/translated","Passport copy","Statement of intended use"])],
 warn=["Make sure names and spellings are consistent across all documents."],
 faqs=[("Must every foreign document be apostilled?","It depends on the country of origin and the destination agency. We check the specific requirements.")],
 law="Legalization & sworn translator regulations")

E["stm-police-record"] = dict(
 name="Police Report Certificate (STM)", sub="Surat Tanda Melapor / Police Record",
 short="Police Report Certificate — a required document for many 12-month ITAS applications.",
 intro=["STM (Surat Tanda Melapor) is a police record for foreigners holding stay permits. It is a requirement for ITAS of 12 months and above.",
        "We help obtain the STM at the relevant Regional/District Police, complete with fingerprints and photos."],
 facts=[("Issuer","Indonesian National Police (Baintelkam)"),("Estimated timeline","Approx. 3–7 working days")],
 who=["ITAS holders of 12 months and above"],
 reqs=[("Documents",["Passport and ITAS","Photo","Sponsor guarantee letter","Proof of activity/employment"])],
 warn=["Make sure the STM is still valid at renewal."],
 faqs=[("Is STM the same as SKCK?","No. STM is for foreigners residing in Indonesia, while SKCK is for Indonesian citizens.")],
 law="National Police regulations on foreigner services")

E["sktt"] = dict(
 name="SKTT — Residence Certificate", sub="Surat Keterangan Tempat Tinggal",
 short="SKTT from the civil registry as proof of residence for ITAS/ITAP holders.",
 intro=["SKTT is a residence certificate for foreigners issued by the Population and Civil Registry Office. It is required for ITAS of 12 months or more and for KITAP.",
        "We help with filing, forms and collecting the SKTT."],
 facts=[("Issuer","Local Dukcapil office"),("Estimated timeline","Approx. 3–7 working days")],
 who=["ITAS/ITAP holders who reside in Indonesia"],
 reqs=[("Documents",["Passport & ITAS/ITAP","Photo","Cover/sponsor letter","Proof of address"])],
 warn=["The address on the SKTT must match the residence reported."],
 faqs=[("Is SKTT different from an ID card (KTP)?","Yes. SKTT is for foreigners, KTP for Indonesian citizens.")],
 law="Law No. 24/2013 on Population Administration")

E["lakeb"] = dict(
 name="Presence Report (LAKEB)", sub="Laporan Keberadaan",
 short="Reporting a foreigner's presence to the authorities — a legal duty while living in Indonesia.",
 intro=["Every foreigner must report presence and changes such as a new address. Lakeb can be done online or manually and is part of an ITAS holder's obligations.",
        "We perform periodic reporting and keep all your data in order."],
 facts=[("Recipient","Immigration / local authorities"),("Frequency","On arrival and whenever data changes")],
 who=["All foreigners living in Indonesia"],
 reqs=[("Documents",["Passport and stay permit","Full address","Contact number"])],
 warn=["Late reporting can affect permit renewal."],
 faqs=[("Is Lakeb mandatory for ITAS holders?","Yes, presence reporting is a legal obligation.")],
 law="Law No. 6/2011 Article 71")

E["skld"] = dict(
 name="Self-Report Letter (SKLD)", sub="Surat Keterangan Lapor Diri",
 short="A self-report letter for foreigners who have reported their presence.",
 intro=["SKLD is issued to foreigners who have reported as required and serves as proof of administrative compliance.",
        "We help file and collect the SKLD for various administrative purposes."],
 facts=[("Estimated timeline","Approx. 1–3 working days")],
 who=["Foreigners who need proof of self-reporting"],
 reqs=[("Documents",["Passport","Valid ITAS/ITAP or permit","Residential address"])],
 warn=[],
 faqs=[("When is SKLD needed?","For certain administrative purposes such as public-service applications or permit renewal.")],
 law="Law No. 6/2011")

E["pelaporan-kelahiran"] = dict(
 name="Birth Registration & Affidavit", sub="Pelaporan Kelahiran Anak & Affidavit",
 short="Birth registration for children of foreigners born in Indonesia, plus affidavits for immigration and embassy use.",
 intro=["A child born to foreign parents in Indonesia must have the birth reported. We help obtain the birth certificate, birth registration and affidavits when needed.",
        "These documents matter for the child's passport, family KITAS and embassy needs."],
 facts=[("Output","Birth certificate / birth statement & affidavit"),("Estimated timeline","Approx. 5–14 working days")],
 who=["Foreign parents whose child is born in Indonesia"],
 reqs=[("Documents",["Hospital/midwife birth statement","Parents' passports and stay permits","Parents' marriage certificate","Photos and parents' data"])],
 warn=["The child's name must match the spelling in the parents' passports."],
 faqs=[("Does the child automatically become Indonesian?","Not automatically; citizenship follows the Citizenship Law.")],
 law="Law No. 24/2013 · Law No. 12/2006")

E["perkawinan-campur"] = dict(
 name="Mixed Marriage & Child Citizenship", sub="Perkawinan Campur & Kewarganegaraan Anak",
 short="Administrative support for mixed marriages, spouse KITAP and limited dual citizenship of children.",
 intro=["Mixed marriage has legal consequences for stay permits, citizenship and property. We help with marriage registration, spouse ITAS and KITAP, and children's status.",
        "Children of mixed marriages can hold limited dual citizenship until a certain age under the Citizenship Law."],
 facts=[("Services","Registration, family ITAS, KITAP, child status"),("Legal basis","Law 12/2006 on Citizenship")],
 who=["Indonesian–foreign couples","Children of mixed marriages"],
 reqs=[("Documents",["Marriage certificate legalized/registered","ID/family card of the Indonesian spouse","Passport of the foreign spouse","Birth certificate of the child"])],
 warn=["A prenuptial property-separation agreement should be discussed with a notary before marriage."],
 faqs=[("When must the child choose citizenship?","As regulated, a child with limited dual citizenship must choose after reaching a specified age.")],
 law="Law No. 12/2006 · Law No. 1/1974")

E["naturalisasi"] = dict(
 name="Naturalization — Becoming an Indonesian Citizen", sub="Naturalisasi",
 short="Administrative support for applying to become an Indonesian citizen through naturalization.",
 intro=["Naturalization is the process of becoming an Indonesian citizen, established by Presidential Decree. Conditions include minimum age, residence for a set period, ability to speak Indonesian, acceptance of Pancasila, good health and no criminal record.",
        "The process is long and layered. We help prepare documents, confirm conditions are met and follow through to the decree."],
 facts=[("Determination","Presidential Decree via the Ministry of Law"),("Residence requirement","Residence in Indonesia for the period set by law"),("Estimated timeline","Several months to over a year")],
 who=["Foreigners long settled and integrated","Spouses of Indonesians who qualify"],
 reqs=[("Documents",["Passport, KITAP/ITAS, SKTT","Statement of no dual citizenship","Proof of steady income","Health certificate","Proof of Indonesian-language ability"])],
 warn=["Discuss the consequences of losing your original citizenship before applying."],
 faqs=[("Does Indonesia recognize dual citizenship?","Not for adults. Children are granted limited dual citizenship.")],
 law="Law No. 12/2006 · Government Regulation No. 2/2007")

E["pt-pma"] = dict(
 name="PT PMA (Foreign-Owned Company) Establishment", sub="Pendirian PT PMA",
 short="Set up a PT PMA complete with NIB, licences, bank account and investor ITAS in one package.",
 intro=["A PT PMA is a limited liability company with foreign capital. It allows foreign shareholding in business activities that are open to foreign investment, with investment value and paid-up capital per regulation.",
        "We guide every stage: choosing KBLI, deed, Ministry of Law decree, tax ID, NIB, business licence, up to investor ITAS and LKPM obligations."],
 facts=[("Entity","Limited liability company (PT) with foreign capital"),("Output","Deed, Ministry decree, NPWP, NIB, business licence"),("Estimated timeline","Approx. 2–4 weeks depending on KBLI and licences"),("Follow-up","Investor ITAS / Work KITAS for shareholders & directors")],
 who=["Foreign investors who want to open a business","Multinationals opening a branch"],
 reqs=[("Foreign founder documents",["Passport","Address & personal documents","Bank reference letter (as needed)"]),
       ("Business documents",["Business activity plan & KBLI","Office address (virtual or rented office) with proof","Share composition, authorized and issued capital"])],
 warn=["Choose the correct KBLI — not every sector is open to foreign capital.","Make sure the office address complies with zoning and can be verified."],
 faqs=[("What is the minimum PT PMA capital?","Investment value and paid-up capital are set by KBLI and investment rules; we explain current figures in consultation."),("Does a foreign shareholder automatically get an ITAS?","Not automatically. The Investor ITAS application is separate with its own documents.")],
 law="Law No. 25/2007 · Law No. 40/2007 · Job Creation Law")

E["pt-lokal"] = dict(
 name="Local PT (Limited Liability Company)", sub="Pendirian PT Lokal",
 short="Establish a PT for local entrepreneurs or foreigners partnering with Indonesians — deed, decree, NIB, licences.",
 intro=["A PT is a legal entity with limited liability. It is established by notarial deed, approved in AHU Online, then registered for tax ID and NIB through OSS.",
        "We help determine ownership structure, KBLI and required licences."],
 facts=[("Output","Deed, Ministry decree, NPWP, NIB"),("Estimated timeline","Approx. 1–2 weeks")],
 who=["Local entrepreneurs","Foreigners partnering with Indonesians"],
 reqs=[("Documents",["Founders' ID & tax ID","Business plan & KBLI","Office address","Board of directors and commissioners"])],
 warn=[],
 faqs=[("How many shareholders at minimum?","At least 2 shareholders for a regular PT; the sole-proprietor PT for micro and small businesses has separate rules.")],
 law="Law No. 40/2007 on Limited Liability Companies")

E["pt-perorangan"] = dict(
 name="Sole-Proprietor PT (Micro & Small Business)", sub="PT Perorangan",
 short="Single-founder PT for Indonesian micro and small businesses with a fast process.",
 intro=["A sole-proprietor PT lets one Indonesian citizen establish a legal entity without a notarial deed, using only a declaration of establishment in the AHU system. Suitable for micro and small businesses.",
        "We help with registration, tax ID and NIB so your business becomes legal quickly."],
 facts=[("Founder","1 adult Indonesian citizen"),("Estimated timeline","Approx. 1–3 working days")],
 who=["Micro and small business owners who need a simple legal entity"],
 reqs=[("Documents",["ID card & tax ID","Business address","KBLI and capital"])],
 warn=[],
 faqs=[("Can a sole-proprietor PT take foreign capital?","No. It is for Indonesian citizens as sole founder.")],
 law="Job Creation Law · Government Regulation No. 8/2021")

E["cv-firma"] = dict(
 name="CV, Firm & Civil Partnership Establishment", sub="Pendirian CV, Firma & Persekutuan Perdata",
 short="Establishing partnership entities: CV, Firm and Civil Partnership.",
 intro=["CV, Firm and Civil Partnership are non-PT business forms suited to family businesses or simple partnerships. The choice affects liability and tax.",
        "We help choose the form, draft the deed and register the NIB."],
 facts=[("Output","Deed, registration, NPWP, NIB"),("Estimated timeline","Approx. 3–7 working days")],
 who=["Small and medium business owners","Family business partners"],
 reqs=[("Documents",["Parties' ID & tax ID","Business address","Business activity plan"])],
 warn=[],
 faqs=[("What is the difference between a CV and a PT?","A CV has active and limited partners with different liability; a PT is a legal entity with limited liability.")],
 law="Commercial Code · Law No. 40/2007")

E["yayasan-perkumpulan"] = dict(
 name="Foundation & Association (Legal Entity) Establishment", sub="Pendirian Yayasan & Perkumpulan",
 short="Establishing legally recognized foundations and associations for social, education and religious work.",
 intro=["Foundations and associations are non-profit legal entities. We assist with drafting the deed, articles of association, Ministry of Law approval and tax ID.",
        "Foundations with foreign elements have special rules."],
 facts=[("Output","Deed, Ministry decree, NPWP"),("Estimated timeline","Approx. 2–4 weeks")],
 who=["Social, education and religious organizers"],
 reqs=[("Documents",["Founders'/board's ID","Separated initial assets (foundation)","Aims and objectives","Secretariat address"])],
 warn=[],
 faqs=[("May a foundation do business?","A foundation may carry out business through entities in which it holds shares, as allowed by the Foundation Law.")],
 law="Law No. 16/2001 as amended by Law No. 28/2004 on Foundations")

E["perizinan-nib-kbli"] = dict(
 name="Business Licensing: NIB, OSS, KBLI 2025 & Operational Permits", sub="Perizinan Usaha",
 short="NIB, OSS-RBA, KBLI 2025, business licences and import-export product registration.",
 intro=["Every business must have an NIB and licences according to risk level through OSS-RBA. KBLI determines business type, requirements and openness to foreign capital.",
        "We help choose KBLI, meet technical requirements, obtain operational permits and register import-export products."],
 facts=[("Output","NIB, business/operational licences, standard certificates"),("Estimated timeline","Approx. 3–14 working days")],
 who=["New businesses and companies adding activities"],
 reqs=[("Documents",["Deed & decree of the entity","Company tax ID","Address and proof of business location","KBLI and activity plan"])],
 warn=[],
 faqs=[("What is KBLI 2025?","The latest edition of the Indonesian Standard Industrial Classification. Your KBLI choice affects licensing and capital requirements.")],
 law="Government Regulation No. 5/2021 on Risk-Based Business Licensing")

E["properti-wna"] = dict(
 name="Property for Foreign Nationals", sub="Properti untuk WNA",
 short="Support for owning or controlling property as a foreigner under Indonesian land law.",
 intro=["Foreigners cannot hold land with Freehold (Hak Milik), but can control property through Right to Use (Hak Pakai), leasehold, or through a legal entity (PT PMA) with a Right to Build. There are also rules for apartments (sarusun) for foreigners.",
        "We help verify legality, agreements and safe ownership structures."],
 facts=[("Options","Right to Use · Lease · Right to Build via PT PMA · Apartment units"),("Condition","Stay-permit holder / legal entity depending on the right")],
 who=["Foreigners who want to buy an apartment or house","Property investors"],
 reqs=[("Documents",["Passport & stay permit","Property documents (certificate, building permit)","Sale and purchase binding agreement","Company deed (if via PT PMA)"])],
 warn=["Avoid nominee/name-lending arrangements — high legal risk."],
 faqs=[("May foreigners buy land?","Not with Freehold. Options include Right to Use, long-term lease, or Right to Build through a legal entity.")],
 law="Basic Agrarian Law · Government Regulation No. 18/2021")

E["visa-luar-negeri"] = dict(
 name="Outbound Visas (Americas, Australia, Europe, Asia)", sub="Visa Luar Negeri",
 short="Assistance with tourist, business and visit visas to many popular destinations.",
 intro=["We assist with visa applications to the USA, Australia, UK, Japan, South Korea, China, India, the Netherlands, France, New Zealand and many other countries.",
        "Services include eligibility checks, document preparation, form completion, biometrics/interview scheduling and support after the visa is issued."],
 facts=[("Popular countries","USA · Australia · UK · Japan · South Korea · China · India · Netherlands · France · New Zealand"),("Visa types","Tourist, business, family, student, work (by country)"),("Note","The final decision rests with the destination embassy")],
 who=["Indonesians and foreigners traveling abroad","Families needing group visas"],
 reqs=[("General documents",["Passport valid at least 6 months","Photo meeting destination-country standards","Proof of funds, employment and travel purpose","Itinerary and accommodation"])],
 warn=["Each country has different rules — do not rely on a previous visa's documents."],
 faqs=[("Can a refused visa be re-applied for?","Yes, but the refusal reasons should be analysed first. We help evaluate.")],
 law="Destination-country rules")
