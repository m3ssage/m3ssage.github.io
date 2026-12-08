---
title: "The Human in the Loop Is the Crumple Zone"
date: 2026-12-08T10:57:06+01:00
description: "Europe delayed its AI rules, withdrew its AI liability directive and pushed the risk into product law. The constraint on deployment is not what models can do, but who can explain a decision afterwards."
authors:
- eelco
categories:
  - AI
  - Economics
  - Society
tags:
  - AI Act
  - liability
  - insurance
  - automation bias
  - human oversight
  - product liability
  - Boeing 737 MAX
  - SyRI
---
![A close-up of a notary's calligraphic flourish on aged paper: a large ornamental cross pattern with the word BENEDIC worked into it twice, in black ink on a cream background](/assets/the-human-in-the-loop-is-the-crumple-zone.png){ align=right width="250" loading=lazy }

On 27 July 2026 a regulation entered into force that moved Europe's deadline for policing artificial intelligence by more than a year. Regulation (EU) 2026/1744 amended Article 113 of the AI Act. The obligations for high-risk systems in Annex III now apply from 2 December 2027. Those for AI embedded in regulated products apply from 2 August 2028.

The reason given in its own recital is not that the technology needed more time. It is that the machinery around it did not arrive.

The recital names the cause: "The delayed availability of standards, common specifications, and alternative guidance and the delayed establishment of national competent authorities lead to challenges that jeopardise the effective entry into application of those obligations."

Standards, guidance, authorities. The law was written, then it waited for the people who would apply it.

That delay is a better entry point into this debate than any benchmark. The binding constraint on AI is turning out to be a person. Who is prepared to put their name to a decision? Who absorbs the loss when it goes wrong, and who explains afterwards why it was made?

<!-- more -->

### Europe went looking for someone to hold responsible, and changed its mind

The AI Act was never a liability instrument. It puts duties on providers and deployers, and requires a risk management system, data control, technical docs, automatic logging, transparency, accuracy and robustness. Article 14 asks that high-risk systems be designed so they "can be effectively overseen by natural persons during the period in which they are in use."

Framing oversight as a design requirement reveals something. Regulation can specify that a human is present. It cannot make that human competent to intervene, informed enough to notice, or given the time to act.

Brussels tried a second instrument. The AI Liability Directive would have created a presumption of causality. A claimant facing an opaque model would not have had to prove what happened inside it. That proposal was announced for withdrawal in the Commission's 2025 work programme and formally withdrawn in October 2025. The European Parliament's legislative train records its status as "Withdrawn."

What replaced it is older and blunter. Directive (EU) 2024/2853 is the revised Product Liability Directive. It defines a product to include software. Recital 13 goes further: "a developer or producer of software, including AI system providers ... should be treated as a manufacturer." From 9 December 2026 an AI provider is a manufacturer, subject to no-fault liability.

Except the Directive compensates a narrow set of harms: death, personal injury, property damage, and the destruction of non-professional data. A wrong answer that costs a business money is not on that list. Pure economic loss from a plausible-sounding sentence stays a claim under ordinary negligence law in most of Europe. You bring it against a supplier whose terms say the output is provided "as is."

### The insurers are writing themselves out of the question

If liability were merely a cost, a market would price it. Look at what the market is doing.

In January 2026 the Insurance Services Office added optional endorsements to commercial general liability policies. They exclude injury and damage "arising out of" generative AI. The wording is broad enough to cover text, images, audio, video and code.

Berkley went further with an "absolute" exclusion for management liability, barring claims "based on, arising out of, or attributable to" the use, deployment or development of AI. Hamilton's professional liability endorsement excludes claims "based upon, arising out of, or in any way involving any actual or alleged use of 'generative artificial intelligence' by the insured."

Coverage lawyers have a name for what these endorsements end. Until now AI losses were absorbed by traditional policies because nothing in them said otherwise, an arrangement called "silent AI." It is closing. As of December 2026, no court had interpreted any of these exclusions.

A market for affirmative cover does exist. Chaucer and Armilla launched a standalone AI liability product in April 2025. It covers US insureds for hallucinations and model drift, up to US$25 million per insured.

Still, Deloitte sizes the whole global AI insurance premium pool at around US$4.7 billion a year by 2032. That is not a large number next to the activity being insured. The insurers have not concluded that AI risk is unknowable. They have concluded it is uneconomic at the price buyers will pay, and they are doing what insurers always do about that. They narrow the wording.

### What human oversight actually measures

Article 14 assumes a person who watches, notices and intervenes. The human factors literature has spent four decades measuring how that goes.

Mosier and colleagues defined automation bias as "omission and commission errors resulting from the use of automated cues as a heuristic replacement for vigilant information seeking and processing."

The simulator numbers are not close. In a 25-pilot study, pilots missed 55 percent of automation failures. After a false fire warning, every one of them shut down a healthy engine.

In a NASA-funded experiment, participants had an automated helper. They scored 65 percent on six unannounced error events. Without the aid, the same events were caught with 97 percent accuracy. A 2012 review looked at decision-support software in medicine. When the advice was wrong, it raised the risk of an incorrect decision by 26 percent.

The presence of a human in the loop is therefore not a control. It is a variable whose effect has been measured, and the measurement is that the automated cue replaces the alertness it was meant to support.

Madeleine Clare Elish named this in 2019. She called it the moral crumple zone: the way "responsibility for an action may be misattributed to a human actor who had limited control over the behavior of an automated or autonomous system."

The metaphor is uneven on purpose. "While the crumple zone in a car is meant to protect the human driver," she wrote, "the moral crumple zone protects the integrity of the technological system, at the expense of the nearest human operator."

Ben Green studied 41 rules that require human oversight of government algorithms. They "provide a false sense of security in adopting algorithms," he found, and "enable vendors and agencies to shirk accountability for algorithmic harms."

### Two crashes, 346 people, and a loop that was never closed

On 29 October 2018 Lion Air flight 610 went into the sea with 189 people aboard. On 10 March 2019 Ethiopian Airlines flight 302 followed, with 157. The common cause was a routine called MCAS, which pushed the nose down in response to a faulty angle-of-attack input.

The pilots were the human in the loop. Indonesia's KNKT found that "no information about MCAS was given in the flight crew manuals and MCAS was not included in the flight crew training."

Ethiopia's investigation called Boeing's silence "an error of omission." Boeing, it noted, "assumed that pilots would recognize and address it."

The US House Transportation Committee rejected the comfortable explanation. The Lion Air captain "had accumulated over 5,100 hours of flight time," indicating "seasoned pilots." Boeing, the committee found, "chose not to inform the vast majority of MAX pilots about the very existence of MCAS."

You cannot oversee a system whose existence you have not been told about. Boeing paid more than US$2.5 billion under a deferred prosecution agreement.

### The same shape, in a Dutch courtroom

In February 2020 the District Court of The Hague declared the Netherlands' SyRI welfare fraud detection system without binding effect. The reasoning was not that the model was inaccurate. It was that the model could not be examined.

"The risk model and indicators ... are not public nor are they known to the data subjects," the court found.

That made the legislation "insufficiently transparent and verifiable," and so contrary to Article 8 of the European Convention on Human Rights.

The childcare benefits affair ran on the same logic at greater scale. The Dutch data protection authority examined how the tax administration handled applications. It found that nationality was used "as an indicator in a system that automatically designated certain applications as risky."

Its conclusion was flat: "the entire system was designed in a discriminatory way and was used as such."

The parliamentary probe found that basic principles of the rule of law had been broken. The reproach, it said, reached the legislature and the judiciary as well as the administration. Around 26,000 people had been assessed as affected by July 2022. The cabinet resigned in January 2021.

### Where the rule already works

Two professions have answered the question, and their answer does not depend on a human watching a screen.

The Dutch accountants' body, the NBA, states in its 2026 guidance that AI is a tool. The certified professional, it says, retains full and undivided responsibility.

More useful is the operational rule. "Alleen AI-output kan nooit als voldoende en geschikte controle-informatie worden beschouwd." AI output alone can never count as sufficient and appropriate audit evidence.

That is a testable standard, and it is a standard about evidence rather than attention. It does not ask whether the auditor was watching. It says what the auditor may hand in as proof.

The difference matters if you are the one signing. A rule about attention leaves you arguing afterwards about what you noticed. A rule about evidence tells you, before you start, what you will be allowed to point at. The Dutch centre for structural safety takes the same line. AI output "mag nooit zonder inhoudelijke controle worden overgenomen," may never be adopted without checking. The constructor or checker stays responsible.

There is a complication worth naming. In the Netherlands the title "constructeur" is not protected, so anyone may call themselves one and submit calculations. In the United States a PE licence is issued by the state. The difference is whether the signature is backed by an institution that can be struck off.

### The counterexample that has to be conceded

Any claim that liability is the universal brake has to survive automated credit. Upstart states that "more than 90% of loans are fully automated, with no human intervention," and originated 558,014 loans in the second quarter of 2026. These are high-stakes decisions made at machine speed with nobody signing each one.

But look at what survived. The Consumer Financial Protection Bureau requires creditors to give accurate reasons for a refusal, even when a complex algorithm decides. Its guidance says, in four words that could serve as the thesis of this argument: "There is no special exemption for artificial intelligence."

The decision can be unsigned. The explanation cannot. What the regulator removed was the ritual of a human clicking approve. What it kept was the obligation to account for the outcome.

### What the adoption numbers do and do not show

Sectors with high liability exposure do seem to adopt more slowly. Eurostat reports that 62.52 percent of EU enterprises in information and communication used AI in 2025, against 10.79 percent in construction.

The measure then falls apart across the Atlantic. The American Medical Association reports that 81 percent of US physicians used AI in their practices in 2026, more than double the 2023 rate. Developer surveys put their own figure at 80 percent. The rates are almost identical and the liability exposure is not.

What differs is what the AI is allowed to decide, and the AMA's finding on that is direct. "Clear liability frameworks rank highest among regulatory actions essential to build physician trust and increase adoption of AI tools."

Asked what would help, physicians named liability design before capability, before cost, before accuracy.

### The question is not whether the machine may decide

Europe spent two years drafting rules about what AI may do. It then delayed them for want of the institutions that would enforce them. It withdrew the directive that would have made claims possible. What it settled on is product liability that covers broken arms but not broken promises.

In that gap, insurers are narrowing their wordings. The human in the loop absorbs the consequences for systems built to be opaque to them. The metaphor is exact. A crumple zone is not a safety feature for the occupant of the car. It is a designed deformation, placed where the energy can be absorbed at the least cost to the structure.

The professions that have this right do not rely on attentiveness. They rely on a rule about evidence. An auditor may not submit AI output as proof. A constructor may not adopt a calculation without checking it. Where an institution stands behind the title, they may not use it unbacked.

So the useful question about any AI system is not what it can do. It is: when this is wrong, who will be asked to explain it, and what will they be permitted to answer with? Where that question has a real answer, deployment moves. Where it does not, we get a person at a screen. They watch a process they cannot see, and carry the blame for a decision they did not make.

### Sources

- [Regulation (EU) 2024/1689 (AI Act), consolidated text](https://publications.europa.eu/resource/celex/32024R1689)
- [Regulation (EU) 2026/1744 (digital omnibus on AI)](https://publications.europa.eu/resource/celex/32026R1744)
- [European Commission: regulatory framework for AI](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- [Directive (EU) 2024/2853 (Product Liability Directive)](https://publications.europa.eu/resource/celex/32024L2853)
- [European Parliament Legislative Train: AI Liability Directive, status Withdrawn](https://www.europarl.europa.eu/legislative-train/theme-a-europe-fit-for-the-digital-age/file-ai-liability-directive)
- [Insurance Journal: AI exclusions in liability policies](https://www.insurancejournal.com/magazines/mag-features/2026/12/07/894423.htm)
- [Lloyd's Market Association: AI and the international E&O market](https://lmalloyds.com/campaigns/the-impact-of-artificial-intelligence-on-the-international-eo-market/)
- [Lloyd's Market Association: AI loss scenarios survey](https://lmalloyds.com/campaigns/understanding-ai-exposures-ai-loss-scenarios-survey-results)
- [Chaucer and Armilla: standalone AI liability product](https://media.chaucergroup.com/documents/Press_release_-_Chaucer_x_Armilla_AI.pdf)
- [Munich Re: insuring AI](https://www.munichre.com/en/solutions/for-industry-clients/insure-ai.html)
- [Deloitte: insurance for AI risk](https://www.deloitte.com/us/en/insights/industry/financial-services/risk-insurance-for-ai.html)
- [Elish, Moral Crumple Zones, Engaging Science, Technology, and Society 5 (2019)](https://estsjournal.org/index.php/ests/article/download/260/177)
- [Parasuraman and Riley, Humans and Automation, Human Factors 39(2) (1997)](https://web.mit.edu/16.459/www/parasuraman.pdf)
- [NASA: flight-part-task automation study, NASA/CR-1998-207767](https://ntrs.nasa.gov/citations/19980048379)
- [JAMIA: automation bias in decision support, 19(1) (2012)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3240751)
- [Green, The Flaws of Policies Requiring Human Oversight of Government Algorithms (arXiv:2109.05067)](https://arxiv.org/abs/2109.05067)
- [KNKT: Lion Air JT610 final report](https://www.flightradar24.com/blog/wp-content/uploads/2019/10/JT610-PK-LQP-Final-Report.pdf)
- [EAIB: Ethiopian Airlines ET302 final report](https://bea.aero/fileadmin/user_upload/ET_302__B737-8MAX_ACCIDENT_FINAL_REPORT.pdf)
- [US House Committee on Transportation and Infrastructure: 737 MAX report](https://democrats-transportation.house.gov/imo/media/doc/final_boeing_737_max_report1.pdf)
- [US Department of Justice: Boeing deferred prosecution agreement](https://www.justice.gov/archives/opa/pr/boeing-charged-737-max-fraud-conspiracy-and-agrees-pay-over-25-billion)
- [Rechtbank Den Haag: SyRI judgment, ECLI:NL:RBDHA:2020:1878](https://uitspraken.rechtspraak.nl/details?id=ECLI:NL:RBDHA:2020:1878)
- [Autoriteit Persoonsgegevens: tax administration ruling, 17 July 2020](https://autoriteitpersoonsgegevens.nl/actueel/werkwijze-belastingdienst-in-strijd-met-de-wet-en-discriminerend)
- [Tweede Kamer: Ongekend onrecht, eindverslag ondervragingscommissie](https://tweedekamer.nl/sites/default/files/atoms/files/20201217_eindverslag_parlementaire_ondervragingscommissie_kinderopvangtoeslag.pdf)
- [NBA: Leidraad 2, AI toegepast (2026)](https://www.nba.nl/siteassets/tools-en-ondersteuning/publicaties/2026/20260604-ai-leidraad-2-ai-toegepast.pdf)
- [PCAOB: staff spotlight on generative AI](https://pcaobus.org/documents/generative-ai-spotlight.pdf)
- [Kennisportaal Constructieve Veiligheid: verantwoord gebruik van AI](https://kpcv.nl/verantwoord-gebruik-van-ai-in-relatie-tot-constructieve-veiligheid/)
- [CFPB: adverse action notices and artificial intelligence](https://www.consumerfinance.gov/archive/newsroom/cfpb-issues-guidance-on-credit-denials-by-lenders-using-artificial-intelligence/)
- [Eurostat: use of artificial intelligence in enterprises, 2025](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Use_of_artificial_intelligence_in_enterprises)
- [AMA: physician AI usage survey 2026](https://www.ama-assn.org/press-center/ama-press-releases/ama-ai-usage-among-doctors-doubles-confidence-technology-grows)
- [MIT Project NANDA: The GenAI Divide](https://mlq.ai/media/quarterly_decks/v0.1_State_of_AI_in_Business_2025_Report.pdf)
- [Wikimedia Commons: Signature notaire espagnol (public domain)](https://commons.wikimedia.org/wiki/File:Signature_notaire_espagnol.jpg)
