---
title: "The Human in the Loop Is the Crumple Zone"
date: 2026-12-08T10:57:06+01:00
description: "Europe delayed its AI rules, withdrew its AI liability directive and pushed the risk into product law. The constraint on deployment is not what models can do, but who can explain a decision afterwards."
authors:
- eelco
categories:
  - AI
  - Society
  - Technology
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

Twenty-five airline pilots sat in a simulator. A fire warning lit up. It was false. Every single one of them shut down a healthy engine.

Not a test of skill. A test of what happens when a person is put in charge of a machine that speaks with authority. The pilots were experienced, they were watching the instruments, and the cue replaced the alertness it was meant to support.

Everything below is a variation on that number.

<!-- more -->

### The phrase "human in the loop" is doing more work than it can carry

It sounds like a safeguard. In law it is now a design requirement. Article 14 of Europe's AI Act asks that high-risk systems be built so they "can be effectively overseen by natural persons during the period in which they are in use."

Regulation can require that a human is present. It cannot make that human competent to intervene, informed enough to notice, or given the time to act.

Operators describe the same ceiling from the inside. At the Forbes CIO Summit in November, Vanguard's global CIO, Nitin Tandon, said that having a person look at every AI output "does not scale", because "either the human will become a bottleneck or the process just becomes a rubber stamp exercise." The role he gives humans is to set the boundaries, review the exceptions and own the consequential decisions.

So the question here is not whether AI is clever enough to trust. It is narrower: when a system like this is wrong, who is asked to explain it, and what are they allowed to answer with? Follow that and the debate about capability starts to look like a distraction.

If you sign off on work a model produced, this is your problem before it is anyone else's.

### The number underneath the phrase

Human factors researchers have a name for what happened in that simulator. Mosier and colleagues called it automation bias: "omission and commission errors resulting from the use of automated cues as a heuristic replacement for vigilant information seeking and processing."

They also missed 55 percent of automation failures, on top of the engine.

Three details make it harder to dismiss. These were current, type-qualified airline pilots with 12,370 hours of flying behind them. They had trained on the task and were reminded that a real engine fire trips five other indicators. The false alert was contradicted by every other instrument in front of them. The failures, the authors note, were "easily detectable by use of relevant information available from other cockpit instruments."

And the pilots who missed the most were the most experienced. Omission rates tracked total flight hours, so experience made them worse at catching a failure, not better. Two-thirds came away with a false memory of a warning cue that had never been there. Most striking, the same pilots said on the questionnaire afterwards that a single alert without supporting cues would not justify shutting an engine down. They knew the right answer. They had just done the opposite.

A NASA-funded experiment found the same pattern: 65 percent accuracy on six unannounced error events with a monitoring aid, against 97 percent without it. A 2012 review of decision-support software in medicine found that wrong advice raised the risk of an incorrect decision by 26 percent.

A person watching a screen is not a control. It is a variable, and its effect has been measured.

### A loop the pilots were never told existed

On 29 October 2018 Lion Air flight 610 went into the sea with 189 people aboard. On 10 March 2019 Ethiopian Airlines flight 302 followed, with 157. Between them, 346 people. The common cause was a routine called MCAS, which pushed the nose down in response to a faulty angle-of-attack input.

The pilots were the human in the loop. Indonesia's KNKT found that "no information about MCAS was given in the flight crew manuals and MCAS was not included in the flight crew training."

Ethiopia's investigation called Boeing's silence "an error of omission." Boeing, it noted, "assumed that pilots would recognize and address it."

The US House Transportation Committee rejected the comfortable explanation. The Lion Air captain "had accumulated over 5,100 hours of flight time," it noted, indicating "seasoned pilots."

Boeing, the committee found, "chose not to inform the vast majority of MAX pilots about the very existence of MCAS."

You cannot oversee a system whose existence you have not been told about. Boeing paid more than US$2.5 billion under a deferred prosecution agreement.

### The same shape, without an aircraft

In February 2020 the District Court of The Hague declared the Netherlands' SyRI welfare fraud detection system without binding effect. The reasoning was not that the model was inaccurate. It was that the model could not be examined.

"The risk model and indicators ... are not public nor are they known to the data subjects," the court found.

That made the legislation "insufficiently transparent and verifiable," and so contrary to Article 8 of the European Convention on Human Rights.

The childcare benefits affair ran on the same logic at greater scale. The Dutch data protection authority found that nationality was used "as an indicator in a system that automatically designated certain applications as risky."

Its conclusion was flat. "The entire system was designed in a discriminatory way and was used as such."

The parliamentary probe found that basic principles of the rule of law had been broken, and that the reproach reached the legislature and the judiciary as well as the administration. Around 26,000 people had been assessed as affected by July 2022. The cabinet resigned in January 2021.

A pilot who was not told about MCAS and a parent who was not told why an application was flagged are in the same position. Both were nominally in charge. Neither could see the thing that decided.

### Europe tried to fix this, and made it narrower

Here the story takes a turn that is easy to miss, because it happened quietly and in two directions at once.

The first attempt was the AI Act, which puts duties on providers and deployers: risk management, data control, technical docs, logging, transparency, accuracy and robustness. Then, on 27 July 2026, Regulation (EU) 2026/1744 amended Article 113 and moved the deadlines. High-risk systems in Annex III now apply from 2 December 2027, and systems embedded in regulated products from 2 August 2028.

The reason given in the regulation's own recital is not that the technology needed more time. It is that the machinery around it did not arrive. "The delayed availability of standards, common specifications, and alternative guidance and the delayed establishment of national competent authorities lead to challenges that jeopardise the effective entry into application of those obligations."

Standards, guidance, authorities. The law was written, then it waited for the people who would apply it.

The second attempt went further and then vanished. The AI Liability Directive would have created a presumption of causality, so a claimant facing an opaque model would not have had to prove what happened inside it. It was announced for withdrawal in the Commission's 2025 work programme and formally withdrawn in October 2025. The European Parliament's legislative train now records its status as "Withdrawn."

What replaced it is older and blunter. Directive (EU) 2024/2853, the revised Product Liability Directive, defines a product to include software. Recital 13 goes further: "a developer or producer of software, including AI system providers ... should be treated as a manufacturer." From 9 December 2026 an AI provider is a manufacturer under no-fault liability.

Except the Directive compensates a narrow set of harms: death, personal injury, property damage, and the destruction of non-professional data. A wrong answer that costs a business money is not on that list. Pure economic loss from a plausible-sounding sentence stays a claim under ordinary negligence law in most of Europe, brought against a supplier whose terms say the output is provided "as is."

That clause is not the last word. A court can set aside a term it finds unreasonably harsh, and no supplier escapes intent or gross negligence. What the Directive leaves out is the cheap, no-fault route. The one that does not require a business to prove what went on inside a model it cannot see.

Europe wanted someone to hold responsible. It ended up with a rule that covers a broken arm and not a broken promise.

### The market looked at the risk and stepped back

If liability were merely a cost, someone would price it and life would continue. Watch what the insurers did instead.

In January 2026 the Insurance Services Office added optional endorsements to commercial general liability policies. They exclude injury and damage "arising out of" generative AI, in wording broad enough to cover text, images, audio, video and code.

Berkley went further with an "absolute" exclusion for management liability, barring claims "based on, arising out of, or attributable to" the use, deployment or development of AI. Hamilton's professional liability endorsement excludes claims involving "any actual or alleged use of 'generative artificial intelligence' by the insured."

Coverage lawyers have a name for what these endorsements end. Until now AI losses were absorbed by traditional policies because nothing in them said otherwise, an arrangement called "silent AI." It is closing. As of December 2026, no court had interpreted any of these exclusions.

A market for the affirmative version does exist: Chaucer and Armilla launched a standalone AI liability product in April 2025, covering US insureds for hallucinations and model drift up to US$25 million. Deloitte still sizes the whole global AI premium pool at around US$4.7 billion a year by 2032, which is not a large number next to the activity being insured. The insurers have not concluded that AI risk is unknowable. They have concluded it is uneconomic at the price buyers will pay.

### Two professions that already have a rule

Two professions have answered the question, and neither answer depends on a human watching a screen.

The Dutch accountants' body, the NBA, states in its 2026 guidance that AI is a tool. The certified professional, it says, retains full and undivided responsibility. More useful is the operational rule underneath that: "Alleen AI-output kan nooit als voldoende en geschikte controle-informatie worden beschouwd." AI output alone can never count as sufficient and appropriate audit evidence.

That is a testable standard about evidence rather than attention. It does not ask whether the auditor was watching. It says what the auditor may hand in as proof.

The difference matters if you are the one signing. A rule about attention leaves you arguing afterwards about what you noticed. A rule about evidence tells you, before you start, what you may point at.

The Dutch centre for structural safety takes the same line. AI output "mag nooit zonder inhoudelijke controle worden overgenomen," may never be adopted without checking, and the constructor stays responsible.

### Where this argument breaks, if it breaks

Any claim that liability is the universal brake has to survive automated credit. Upstart states that "more than 90% of loans are fully automated, with no human intervention," and originated 558,014 loans in the second quarter of 2026. High-stakes decisions, made at machine speed, with nobody signing each one.

Look at what survived. The Consumer Financial Protection Bureau requires creditors to give accurate reasons for a refusal, even when a complex algorithm decides. Its guidance says, in four words that could serve as the thesis here: "There is no special exemption for artificial intelligence."

The decision can be unsigned. The explanation cannot. What the regulator dropped was the ritual of a human clicking approve. What it kept was the obligation to account for the outcome.

And the headcount numbers refuse to cooperate with the simple version of the story. Eurostat reports 62.52 percent of EU enterprises in information and communication using AI in 2025, against 10.79 percent in construction. Across the Atlantic that pattern dissolves: the American Medical Association puts physician use at 81 percent, developer surveys put their own figure at 80. The rates are almost identical and the exposure is not.

What differs is what the AI is allowed to decide. Most of that 81 percent is administrative: the AMA reports the common uses "are centered on medical research summarization and clinical care documentation." Writing up a consultation is not the risk of deciding what is wrong with the patient.

For the high-stakes work the stated blocker is explicit. "Clear liability frameworks rank highest among regulatory actions essential to build physician trust and increase adoption of AI tools." Physicians named liability design before capability, before cost, before accuracy.

### The human moves to the threshold

Vanguard runs the version Tandon describes. The firm started two client-facing tools, a digital advisor and an AI assistant on its website and in its app, with a small group of clients under 100% human oversight. Each output is scored by a set of AI judges for content accuracy, tone, regulatory compliance, usefulness and safety. A score inside the pre-set thresholds lets the answer through; one that falls outside sends it to a person. Ten months in, the firm says it is scaling the tools and reducing the amount of human oversight.

The shape differs from the one the AI Act describes: a person at the boundary rather than at every output. It also moves the question of this article up one level. The gate that decides whether a person ever sees an answer is itself a model. Who calibrated the judges, who set the thresholds, and what can they answer with when a judge lets a wrong answer through?

The audit rule above does not get easier to meet by adding a model to the loop. AI output alone can never count as sufficient and appropriate audit evidence, and a panel of AI judges is still AI output. A judge can clear a decision. Someone still has to explain it.

### What you would hand in as proof

The crumple zone in a car is not a safety feature for the driver. It is a designed deformation, placed where the energy is absorbed at the least cost to the structure.

Madeleine Clare Elish borrowed the image in 2019: "responsibility for an action may be misattributed to a human actor who had limited control over the behavior of an automated or autonomous system."

The metaphor is uneven on purpose. "While the crumple zone in a car is meant to protect the human driver," she wrote, "the moral crumple zone protects the integrity of the technological system, at the expense of the nearest human operator."

Ben Green studied 41 rules that require human oversight of government algorithms. They "provide a false sense of security in adopting algorithms," he found, and "enable vendors and agencies to shirk accountability for algorithmic harms."

Twenty-five pilots shut down a healthy engine because a machine told them to. The fix was never to ask them to concentrate harder. It was to tell them the system existed, then change the system.

The useful question about any AI system is not what it can do. It is the one a regulator, an insurer or a court will eventually ask: when this is wrong, who explains it, and what are they permitted to answer with? Where that question has a real answer, deployment moves. Where it does not, we get a person at a screen, watching a process they cannot see, carrying the blame for a decision they did not make.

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
- [Mosier, Skitka, Heers and Burdick, Automation bias: decision making and performance in high-tech cockpits, International Journal of Aviation Psychology 8(1) (1998)](https://pubmed.ncbi.nlm.nih.gov/11540946/)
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
- [Forbes: 2026 Forbes CIO Summit](https://forbes.com/sites/forbesliveteam/2026/11/18/2026-forbes-cio-summit)
- [Forbes: Governing the Intelligent Enterprise While Maintaining Trust (video)](https://forbes.com/video/e9064450-1c0b-40ec-b7a8-5aab3b877af1)
- [Instagram: Forbes on Nitin Tandon and human-in-the-loop](https://www.instagram.com/reel/Dg5LWidR71G/)
- [Wikimedia Commons: Signature notaire espagnol (public domain)](https://commons.wikimedia.org/wiki/File:Signature_notaire_espagnol.jpg)
