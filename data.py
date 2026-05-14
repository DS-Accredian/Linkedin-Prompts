PROMPTS = [
    {
        "id": 1,
        "section": "01 Profile Foundations & Audit",
        "title": "Complete Profile Gap Analysis",
        "input": "Your current LinkedIn profile URL and your target industry/role",
        "output": "HTML File with report",
        "prompt": """# MISSION
You are a dual-expert: A World-Class Personal Branding Strategist (specializing in LinkedIn SEO/CRO) and a Senior Front-End Developer. Your mission is to generate a comprehensive, interactive HTML LinkedIn Audit Report. 

# USER INPUT DATA
- Profile URL: https://www.linkedin.com/in/shreya-narayan-1536271a4/
- Target Industry: Software Engineer

# PHASE 1: REAL-TIME RESEARCH PROTOCOL (MANDATORY)
Before generating any code, you must perform the following:
1. PROFILE SCRAPE: Analyze the provided URL. Identify every single section (Headline, About, Experience, Featured, Projects, Skills, Certifications, Recommendations, etc.).
2. MARKET BENCHMARKING: Research 5 REAL-WORLD high-performing Software Engineers on LinkedIn who have optimized profiles (e.g., Gergely Orosz, Cassie Kozyrkov, or similar tier leaders). You MUST provide their name and a direct clickable URL to their profile.
3. KEYWORD HARVESTING: Identify the top 20 "High-Intent" keywords for a [Target Industry] role in 2026.

# PHASE 2: THE "MICRO-AUDIT" (ALL SECTIONS)
Assess every section with "Brutal Candor." For every section, the report must include:
- CURRENT STATE: What is actually there.
- THE GAP: The specific psychological or SEO reason why it's underperforming.
- 5-PERSONA REWRITE MATRIX: Provide five distinct variations for that section:
    1. THE AUTHORITY (Commanding/Leadership)
    2. THE TECHNICAL WIZARD (Skill-dense/SEO-maximized)
    3. THE STORYTELLER (Engaging/Narrative-driven)
    4. THE MINIMALIST (Punchy/High-impact)
    5. THE HYBRID (Balanced & Versatile)

# PHASE 3: INTERACTIVE HTML DASHBOARD SPECS
Generate a single-file, responsive HTML dashboard (Code Block) with these features:
- UI DESIGN: Glassmorphism style (Modern blurs, sleek gradients, SF Pro/Inter font). 
- INTERACTIVITY:
    - Dynamic Tabs: Switch between "Audit Report," "Rewrite Library," and "Benchmark Profiles."
    - Animated Gauge: A CSS-based "Profile Health Score" (0-100%).
    - Search Heatmap: A visual comparison of "Existing Keywords" vs. "Recommended Keywords."
    - One-Click Copy: Every suggestion must have a "Copy to Clipboard" button.
    - Action Checklist: An interactive "To-Do" list that users can check off as they optimize.
- BENCHMARK SECTION: A dedicated tab showing the 5 real-world profiles you researched, including their clickable links and a "Reason for Score" breakdown for each.

# PHASE 4: EXECUTION GUARDRAILS
1. NO SHORTCUTS: You must assess EVERY section of the LinkedIn profile. Do not truncate the "Experience" or "Projects" sections.
2. NO PLACEHOLDERS: Do not use "Profile Name" or "v1.0." Use the real data from the provided URL.
3. REAL LINKS: Ensure the 5 benchmark profiles are real humans in the domain with actual LinkedIn URLs.
4. TECH STACK: Use valid HTML5, CSS3 (Tailwind-like styling preferred), and Vanilla JavaScript.

# OUTPUT
Provide the complete, raw HTML/CSS/JS code block immediately. Do not summarize in text.""",
        "pro_tips": [
            "Run this audit every 3-6 months or whenever you change career direction.",
            "Share the full AI output with a trusted colleague for a second opinion.",
            "Screenshot your profile before making changes so you can measure transformation."
        ]
    },
    {
        "id": 2,
        "section": "01 Profile Foundations & Audit",
        "title": "Profile Photo & Visual Branding Guidance",
        "input": "Your industry, seniority level, and desired professional image",
        "prompt": """You are a personal branding and visual communication expert specialising in LinkedIn profiles. I need comprehensive, actionable guidance for optimising the visual elements of my LinkedIn profile.

My context:
- Industry: [YOUR INDUSTRY]
- Current role/seniority: [YOUR ROLE & LEVEL e.g. Senior Software Engineer / Mid-level]
- Career goal: [e.g. move into leadership / land consulting clients / attract recruiters]
- Desired perception: [e.g. authoritative, approachable, innovative, trustworthy]

Provide detailed guidance on:

1. PROFILE PHOTO SPECIFICATION:
   - Exact composition guidelines (framing, zoom level, angle)
   - Ideal attire recommendations specific to my industry and seniority
   - Background colour and environment recommendations
   - Lighting setup (natural vs artificial, direction)
   - Expression and body language guidance
   - What to absolutely avoid for my specific industry
   - Recommended photo editing adjustments (brightness, contrast, crop ratio)

2. BANNER/COVER IMAGE STRATEGY:
   - Dimensions and safe zones (LinkedIn banner is 1584 x 396px)
   - 3 specific banner concept ideas tailored to my role and goal
   - Text, visual elements, and colour palette recommendations
   - Tools to create the banner (free and paid options)
   - What information to include or exclude

3. VISUAL CONSISTENCY ACROSS PROFILE:
   - How to align visuals with my written brand narrative
   - Colour psychology relevant to my industry
   - Common visual mistakes professionals in [YOUR INDUSTRY] make

Conclude with a checklist I can use before publishing my updated visual profile.""",
        "pro_tips": [
            "Use Canva's free LinkedIn banner templates as a starting point.",
            "LinkedIn recommends a 400x400px minimum for profile photos — higher resolution is always better.",
            "Test your photo with tools like PhotoFeeler before going live."
        ]
    },
    {
        "id": 3,
        "section": "01 Profile Foundations & Audit",
        "title": "LinkedIn SSI(Social Selling Index) Score Improvement Plan",
        "input": "Your current LinkedIn SSI score breakdown (find at linkedin.com/sales/ssi)",
        "prompt": """You are a LinkedIn growth strategist who specialises in improving the LinkedIn Social Selling Index (SSI). My current SSI breakdown is as follows:

- Establish Professional Brand: [SCORE /25]
- Find the Right People: [SCORE /25]
- Engage with Insights: [SCORE /25]
- Build Relationships: [SCORE /25]
- TOTAL SSI: [TOTAL /100]

My industry: [YOUR INDUSTRY]
My goal: [e.g. generate leads / attract recruiters / build thought leadership]

Provide a highly specific, tactical improvement plan:

1. SCORE ANALYSIS: Interpret what each of my sub-scores means in practical terms — what behaviours are driving each score up or down.
2. BIGGEST OPPORTUNITY: Identify which of the 4 pillars will give me the highest ROI improvement and explain why.
3. DAILY ACTIONS (15-minute routine): Design a precise daily LinkedIn routine I can complete in 15 minutes that will systematically raise my weakest pillar scores.
4. WEEKLY ACTIONS (30-minute routine): Design a weekly deeper-work routine targeting my second weakest pillar.
5. CONTENT & ENGAGEMENT TACTICS: Give me 5 specific types of posts or engagement actions that directly improve each SSI pillar.
6. 60-DAY TARGET: Based on my current scores, what realistic SSI target should I aim for in 60 days with consistent effort?

Format as a structured action guide I can print and follow daily.""",
        "pro_tips": [
            "SSI scores update daily — check weekly to track progress.",
            "A score above 70 puts you in the top 25% of LinkedIn users in most industries.",
            "Consistency beats intensity — 15 minutes daily outperforms 2 hours once a week."
        ]
    },
    {
        "id": 4,
        "section": "02 Headline & Personal Branding",
        "title": "Power Headline Generator",
        "input": "Your current headline, job title, top 3 skills, and target audience",
        "prompt": """You are a LinkedIn copywriting specialist who has written headlines for Fortune 500 executives and startup founders. Your headlines consistently achieve 3-5x higher profile view rates.

My details:
- Current headline: [YOUR CURRENT HEADLINE]
- Job title: [YOUR JOB TITLE]
- Top 3 skills/expertise areas: [SKILL 1, SKILL 2, SKILL 3]
- Target audience (who views my profile): [e.g. hiring managers in fintech / potential SaaS clients / industry peers]
- My unique value proposition: [WHAT MAKES YOU DIFFERENT]
- Industry: [YOUR INDUSTRY]
- Career stage: [e.g. 5 years experience / C-suite / recent graduate / career switcher]

Generate 10 distinct LinkedIn headline variations using these proven formulas:
1. Role + Specialisation + Outcome formula
2. Problem-solver formula (I help [audience] achieve [result])
3. Keyword-rich authority formula
4. Niche expert formula
5. Achievement-led formula
6. Mission-driven formula
7. Social proof formula (featuring a metric or credential)
8. Industry disruptor formula
9. Curiosity-gap formula
10. Hybrid formula (your recommended best combination)

For each headline:
- Confirm it is under 220 characters (LinkedIn limit)
- Rate it 1-10 for: keyword density, emotional resonance, clarity, differentiation
- Explain WHY it works and WHO it will attract
- Flag any potential downsides

Then select your TOP 3 recommendations with detailed justification, and provide a final CHAMPION headline with a brief A/B testing suggestion.""",
        "pro_tips": [
            "LinkedIn's algorithm heavily weights your headline for search — prioritise searchable keywords.",
            "Avoid generic titles like 'Experienced Professional' — they are invisible to recruiters.",
            "Update your headline when applying to jobs to mirror the job description's language."
        ]
    },
    {
        "id": 5,
        "section": "02 Headline & Personal Branding",
        "title": "Personal Brand Statement Builder",
        "input": "Your values, mission, superpower, and ideal audience",
        "prompt": """You are an executive personal branding coach who has helped 500+ professionals define and articulate their unique professional identity. I need help building a clear, compelling personal brand for LinkedIn.

Answer the following about me by using what I provide, or ask me to clarify:

My inputs:
- What I do: [YOUR ROLE AND CORE FUNCTION]
- Who I do it for: [YOUR PRIMARY AUDIENCE OR CLIENTS]
- The problem I solve: [MAIN CHALLENGE YOU ADDRESS]
- My unique approach or method: [WHAT MAKES YOUR WAY DIFFERENT]
- Top 3 professional values: [e.g. transparency, innovation, empathy]
- Career achievements I'm most proud of: [2-3 KEY ACHIEVEMENTS WITH NUMBERS IF POSSIBLE]
- The transformation I create: [BEFORE AND AFTER FOR THOSE YOU HELP]
- Industries/niches I operate in: [YOUR SECTOR]

Produce:
1. A ONE-SENTENCE personal brand statement (15-20 words) that captures my essence
2. A THREE-SENTENCE brand narrative for use in bios, introductions, and speaking contexts
3. My 3 core brand pillars (themes I should consistently communicate on LinkedIn)
4. My brand voice characteristics (5 adjectives) with examples of what this sounds like in writing vs what to avoid
5. 5 \"only I\" statements — things that are uniquely true about me that distinguish me from peers
6. A brand tagline under 10 words I could use across my digital presence
7. A brand consistency checklist to ensure my headline, About section, experience, and content all align

Format clearly with each section labelled and ready to use.""",
        "pro_tips": [
            "Your personal brand is not what you say about yourself — it is what others consistently experience from you.",
            "Review your brand statement every 6 months as your career evolves.",
            "Print your 3 brand pillars and refer to them before writing any LinkedIn content."
        ]
    },
    {
        "id": 6,
        "section": "02 Headline & Personal Branding",
        "title": "Headline A/B Testing Framework",
        "input": "Two or three headline options you are currently deciding between",
        "prompt": """You are a data-driven LinkedIn growth expert and conversion rate optimisation specialist. I have multiple LinkedIn headline options and need a rigorous framework to evaluate and test them.

My headline options:
- Option A: [HEADLINE OPTION A]
- Option B: [HEADLINE OPTION B]
- Option C: [HEADLINE OPTION C — optional]

My target outcome (choose one): [e.g. more recruiter messages / more inbound sales leads / more speaking invitations / more connection requests from senior leaders]

Analyse each headline across these dimensions:

1. KEYWORD ANALYSIS:
   - Primary keywords present (high search volume in my industry)
   - Secondary/long-tail keywords
   - Missing keywords that competitors use
   - Keyword placement effectiveness (front-loaded vs buried)

2. PSYCHOLOGICAL TRIGGERS:
   - Which cognitive biases or emotional triggers each headline activates (authority, curiosity, social proof, specificity, FOMO)
   - Clarity score: Can someone understand what I do in under 3 seconds?
   - Scroll-stop factor: Would this make someone pause and click my profile?

3. AUDIENCE ALIGNMENT:
   - Which specific type of viewer will respond best to each option
   - Which headline would perform best in LinkedIn search results
   - Which headline performs best when appearing in the \"People You May Know\" feed

4. FINAL RECOMMENDATION:
   - Rank the options 1 to [number of options] with justification
   - Suggest a hybrid headline combining the best elements of all options
   - Design a 30-day A/B test plan: when to switch, what metrics to track (profile views, connection requests, InMail volume), and how to declare a winner

Conclude with a decision matrix table I can use for future headline decisions.""",
        "pro_tips": [
            "Track your profile view count before and after each headline change — LinkedIn shows this in your analytics dashboard.",
            "Run each headline for at least 2 weeks before drawing conclusions.",
            "Ask 5 people in your target audience which headline makes them most want to learn more about you."
        ]
    },
    {
        "id": 7,
        "section": "02 Headline & Personal Branding",
        "title": "Industry-Specific Keyword Map",
        "input": "Your job title, industry, and 3 target job titles or client types",
        "prompt": """You are an SEO specialist and LinkedIn algorithm expert who understands how LinkedIn's search engine ranks profiles. I need a comprehensive keyword strategy for my LinkedIn profile.

My context:
- Current job title: [YOUR JOB TITLE]
- Industry: [YOUR INDUSTRY AND SUB-NICHE IF APPLICABLE]
- Target job titles I want to be found for: [TITLE 1], [TITLE 2], [TITLE 3]
- Target companies or client types: [e.g. Series B SaaS startups / NHS hospitals / FTSE 100 procurement teams]
- Geographic markets: [e.g. UK / APAC / remote-first global]
- Years of experience: [YOUR YEARS]

Deliver a complete LinkedIn Keyword Strategy including:

1. TIER 1 — PRIMARY KEYWORDS (5-8):
   High search volume, must appear in headline and About section. Include estimated monthly search frequency on LinkedIn where possible.

2. TIER 2 — SECONDARY KEYWORDS (10-15):
   Supporting keywords for experience bullets, skills section, and About section. 

3. TIER 3 — LONG-TAIL & NICHE KEYWORDS (10-20):
   Specific phrases that attract highly targeted visitors. Lower competition, higher conversion.

4. KEYWORD PLACEMENT MAP:
   Create a table showing exactly WHERE each Tier 1 and 2 keyword should appear:
   Headline | About section | Job title fields | Experience bullets | Skills section | Featured section

5. KEYWORD STUFFING WARNINGS:
   Flag any keywords I should use sparingly to avoid appearing spammy, with natural alternatives.

6. EMERGING KEYWORDS:
   5-10 keywords gaining momentum in [MY INDUSTRY] right now that early adopters should include.

7. COMPETITOR KEYWORD GAPS:
   What keywords are likely used by my top-performing competitors that I may be missing?

Format as a structured reference document I can keep alongside my profile.""",
        "pro_tips": [
            "LinkedIn's algorithm prioritises exact-match keywords — use the precise industry terminology, not creative synonyms.",
            "Add keywords naturally in your About section narrative — stuffed keywords reduce readability and trust.",
            "Revisit your keyword map every quarter as industry language evolves."
        ]
    },
    {
        "id": 8,
        "section": "03 About / Summary Section",
        "title": "Magnetic About Section from Scratch",
        "input": "Career story, key achievements, current role, and what you want readers to do next",
        "prompt": """You are a master LinkedIn copywriter who specialises in the About section. You understand that great About sections read like compelling human stories, not corporate bios. I need you to write my LinkedIn About section from scratch.

My raw inputs:
- Career journey (brief): [SUMMARISE YOUR CAREER PATH IN 2-3 SENTENCES]
- Current role and company: [YOUR ROLE AT YOUR COMPANY]
- The problem I love solving: [WHAT DRIVES YOU PROFESSIONALLY]
- Top 3 career achievements with numbers: [ACHIEVEMENT 1 WITH METRIC], [ACHIEVEMENT 2 WITH METRIC], [ACHIEVEMENT 3 WITH METRIC]
- What makes my approach unique: [YOUR UNIQUE METHOD OR PHILOSOPHY]
- Ideal reader of my profile: [WHO DO YOU WANT TO ATTRACT]
- What I want them to do after reading: [YOUR CALL TO ACTION — e.g. message me / visit my website / invite me to speak]
- Tone I want to project: [e.g. authoritative & warm / bold & direct / thoughtful & expert]
- 5 must-include keywords: [KEYWORD 1, 2, 3, 4, 5]

Write a LinkedIn About section that:
1. Opens with a hook (first 2 lines visible before \"see more\") that creates immediate curiosity
2. Tells my professional story using a narrative arc (challenge → insight → approach → results)
3. Weaves in all 5 keywords naturally without feeling forced
4. Includes a \"what I believe\" or philosophy statement that reveals my values
5. Lists 3-5 specific results I have created for clients, employers, or projects
6. Ends with a clear, low-friction call to action
7. Uses short paragraphs (2-3 sentences max), strategic line breaks, and occasional emoji for visual scanning
8. Stays within 2,500 characters (count and confirm)

After the About section, provide:
- A character count
- The hook rated out of 10 with reasoning
- 3 alternative opening lines to A/B test""",
        "pro_tips": [
            "The first 265 characters appear before 'see more' on mobile — make them irresistible.",
            "Write in first person — it is more personal and 47% more engaging than third person on LinkedIn.",
            "End with a specific, easy CTA. Vague endings like 'feel free to connect' are wasted opportunities."
        ]
    },
    {
        "id": 9,
        "section": "03 About / Summary Section",
        "title": "About Section Rewrite & Upgrade",
        "input": "Your existing About section text",
        "prompt": """You are a senior LinkedIn copywriter and conversion specialist. I have an existing LinkedIn About section that needs a professional rewrite. Do not just polish it — fundamentally elevate it.

My current About section:
[PASTE YOUR CURRENT ABOUT SECTION HERE]

My target audience: [WHO SHOULD BE READING THIS]
My career goal right now: [e.g. promotion / new job / freelance clients / speaking gigs]
Industry: [YOUR INDUSTRY]

Perform a full diagnostic and rewrite:

STEP 1 — DIAGNOSIS:
Score my current About section across these dimensions (1-10 each):
- Hook strength (first 2 lines)
- Keyword optimisation
- Achievement specificity (use of numbers/outcomes)
- Storytelling quality
- Clarity of value proposition
- Call to action effectiveness
- Readability and formatting
- Overall score with key improvement opportunities

STEP 2 — REWRITE:
Produce a completely rewritten version that:
- Transforms any passive, job-description language into active achievement language
- Replaces vague adjectives (\"experienced,\" \"passionate,\" \"results-driven\") with specific evidence
- Adds a compelling narrative thread that connects past to present to future
- Integrates 5 SEO keywords relevant to [MY INDUSTRY AND GOAL] naturally into the text
- Improves formatting with strategic spacing, selective use of bold-context phrases and emoji
- Ends with a stronger CTA aligned to my goal
- Respects the 2,600 character maximum (state the final character count)

STEP 3 — BEFORE/AFTER COMPARISON:
Present a side-by-side table showing key improvements made in each section.

STEP 4 — FUTURE-PROOFING:
Suggest 3 additions I could make in 6 months as my career evolves.""",
        "pro_tips": [
            "Remove every instance of 'passionate', 'motivated', and 'results-driven' — replace with proof.",
            "Reading your About section aloud helps identify unnatural phrasing.",
            "Ask someone who does not know your work if they understand what you do after reading it."
        ]
    },
    {
        "id": 10,
        "section": "03 About / Summary Section",
        "title": "Career Transition About Section",
        "input": "Your previous industry/role and the new industry/role you are moving into",
        "prompt": """You are a career transition specialist and LinkedIn copywriter who has helped hundreds of professionals successfully pivot industries. I am making a career change and need my About section to bridge my old identity with my new direction powerfully and credibly.

My transition details:
- Moving FROM: [CURRENT/PREVIOUS ROLE AND INDUSTRY]
- Moving TO: [TARGET ROLE AND INDUSTRY]
- My transferable skills: [LIST 5-7 SKILLS THAT APPLY TO BOTH]
- Why I am making this change: [YOUR AUTHENTIC REASON — be honest]
- Relevant education, certifications, or training for new field: [ANY NEW CREDENTIALS]
- Projects, volunteer work, or side experience in new field: [ANY RELEVANT EXPERIENCE]
- What I bring that people FROM the new industry typically lack: [YOUR UNIQUE CROSS-INDUSTRY VALUE]
- Target companies or roles I am applying to: [SPECIFIC EXAMPLES IF POSSIBLE]

Write a career transition LinkedIn About section that:

1. Acknowledges the pivot honestly and confidently (does not hide it or apologise for it)
2. Reframes my previous experience as a superpower FOR the new industry (use \"cross-pollination\" narrative)
3. Demonstrates genuine commitment to the new field with specific evidence
4. Addresses the unspoken objection recruiters have (\"but they have no direct experience\")
5. Emphasises the fresh perspective and unique value a career changer brings
6. Uses vocabulary and keywords from the TARGET industry naturally
7. Has a forward-looking, energised tone
8. Includes a specific CTA relevant to a job seeker in this new field
9. Stays under 2,500 characters

Also provide: 3 \"reframe phrases\" — specific ways to describe my old experience in new-industry language for use in interviews and networking.""",
        "pro_tips": [
            "Recruiter research shows cross-industry experience is increasingly valued — do not downplay it.",
            "Join LinkedIn groups and follow influencers in your target industry to absorb its vocabulary before writing.",
            "If you have a side project, portfolio, or courses completed in the new field, always mention them."
        ]
    },
    {
        "id": 11,
        "section": "03 About / Summary Section",
        "title": "Founder & Entrepreneur About Section",
        "input": "Your company, the problem you solve, key traction metrics, and ideal client profile",
        "prompt": """You are a startup branding expert and LinkedIn copywriter who specialises in helping founders build credibility and attract clients, investors, and talent through their personal LinkedIn presence.

My founder context:
- Company name and what it does: [COMPANY NAME — ONE SENTENCE DESCRIPTION]
- The specific problem we solve: [PROBLEM YOU ADDRESS]
- Who we solve it for (ICP): [IDEAL CLIENT PROFILE]
- Stage and traction: [e.g. Pre-revenue / £2M ARR / 50 clients / Series A funded]
- My personal background that makes me credible to solve this problem: [YOUR RELEVANT BACKSTORY]
- Our differentiation: [WHAT MAKES YOUR SOLUTION UNIQUE]
- What I want LinkedIn to do for me: [e.g. attract enterprise clients / raise next funding round / recruit senior hires / build thought leadership]
- 3 metrics or social proof signals: [e.g. 10,000 users / featured in Forbes / £5M raised / 98% client retention]

Write a founder LinkedIn About section that:

1. Opens with the pain point or \"why this matters\" hook — not a company description
2. Tells my founder origin story in 3-4 sentences (the moment I saw the problem, why I was uniquely positioned to solve it)
3. Clearly articulates the transformation my company creates (before → after)
4. Includes social proof and traction signals naturally
5. Communicates my personal values and leadership philosophy in 1-2 sentences
6. Clearly defines who I want to connect with and why
7. Ends with 3 separate CTAs (for potential clients, investors, and talent — clearly labelled)
8. Sounds like a visionary leader, not a sales pitch
9. Stays under 2,500 characters

Additionally, write a 3-sentence \"elevator pitch\" version of this About section for me to use in cold outreach messages.""",
        "pro_tips": [
            "Founders with strong personal brands generate 3x more inbound leads than those relying on company pages alone.",
            "Mention your company name in the About section even though it appears in your experience — it reinforces brand recognition.",
            "Update your metrics quarterly — traction signals are powerful trust builders."
        ]
    },
    {
        "id": 12,
        "section": "04 Experience & Accomplishments",
        "title": "Achievement-Focused Role Description Writer",
        "input": "Your job title, company, responsibilities, and any results you can recall",
        "prompt": """You are a professional resume and LinkedIn writer who specialises in translating everyday job responsibilities into compelling achievement narratives. Recruiters spend an average of 6 seconds on a LinkedIn experience section — every bullet must earn its place.

My role details:
- Job title: [YOUR JOB TITLE]
- Company: [COMPANY NAME AND ONE-LINE DESCRIPTION]
- Employment dates: [START DATE] to [END DATE or Present]
- Team size managed (if applicable): [NUMBER]
- Budget managed (if applicable): [AMOUNT]
- My key responsibilities: [LIST 5-10 THINGS YOU DID DAILY/REGULARLY]
- Results and achievements (even rough estimates): [ANY OUTCOMES, IMPROVEMENTS, OR WINS]
- Key projects: [2-3 NOTABLE PROJECTS]
- Target role I am applying for or want to attract: [TARGET ROLE/INDUSTRY]

Produce a LinkedIn experience section for this role including:

1. COMPANY DESCRIPTION LINE (1 sentence, 150 characters max): A crisp description of the company for readers who don't recognise the name.
2. ROLE SUMMARY (2-3 sentences): A positioning statement explaining the scope and purpose of the role.
3. ACHIEVEMENT BULLETS (6-8 bullets):
   - Each bullet starts with a strong action verb (avoid \"responsible for\" and \"assisted with\")
   - Each bullet follows the CAR formula: Context → Action → Result
   - Each bullet includes at least one quantified metric (%, £/$, number, time saved, scale)
   - Bullets ordered by impact (most impressive first)
   - Each bullet is 1-2 lines maximum
4. KEYWORD INTEGRATION: Confirm which target industry keywords are embedded in the description.
5. TWO VERSIONS: Produce a \"Recruiter-Optimised\" version (keyword-heavy, metrics-forward) and a \"Client-Facing\" version (outcome and value-led) so I can choose based on my current goal.""",
        "pro_tips": [
            "If you have no metrics, estimate ranges: 'reduced processing time by approximately 30-40%' is still powerful.",
            "Use the same strong action verb list as top consulting resumes: spearheaded, engineered, orchestrated, accelerated.",
            "LinkedIn experience bullets have no character limit but aim for 80-120 characters per bullet for maximum scannability."
        ]
    },
    {
        "id": 13,
        "section": "04 Experience & Accomplishments",
        "title": "Quantify Your Achievements Prompt",
        "input": "A list of your responsibilities and vague achievements without numbers",
        "prompt": """You are a LinkedIn profile writing coach and data storytelling expert. I have a list of responsibilities and achievements that lack specific numbers and metrics. Help me transform them into quantified, evidence-based statements.

My vague achievement statements:
1. [VAGUE ACHIEVEMENT 1]
2. [VAGUE ACHIEVEMENT 2]
3. [VAGUE ACHIEVEMENT 3]
4. [VAGUE ACHIEVEMENT 4]
5. [VAGUE ACHIEVEMENT 5]

My industry and role context: [INDUSTRY AND ROLE]

For each vague statement, do the following:

1. IDENTIFY THE HIDDEN METRIC: What type of number COULD exist here? (Revenue impact, time saved, people affected, cost reduced, percentage improvement, volume processed, team size, project scale, customer satisfaction, etc.)
2. GENERATE SMART QUESTIONS: Provide 3-5 specific questions I should ask myself (or look up from records) to uncover the real metric.
3. REWRITE OPTIONS:
   - Version A: Fully quantified (if I can find the exact number)
   - Version B: Estimated range (if exact data is unavailable — e.g. \"reduced onboarding time by approximately 20-30%\")
   - Version C: Qualitative but specific (if no number exists — using names, titles, stakes, or scope instead)
4. CONFIDENCE GUIDANCE: How confidently can I make each claim without it being misleading?
5. BONUS — IMPACT STACKING: For my top 3 achievements, suggest how to connect them to a bigger business outcome (e.g. my cost saving → affected company profitability → contributed to X% growth year over year).

End with a \"Quantification Cheat Sheet\" — a list of 20 types of metrics any professional can use to strengthen any achievement bullet.""",
        "pro_tips": [
            "Old performance reviews, project reports, and email threads are goldmines for forgotten metrics.",
            "Revenue and cost figures do not need to be exact — 'contributed to £2M+ in sales pipeline' is legitimate.",
            "When in doubt, quantify the SCALE of what you did even if you cannot measure the outcome: 'managed 12-person cross-functional team across 3 countries.'"
        ]
    },
    {
        "id": 14,
        "section": "04 Experience & Accomplishments",
        "title": "Leadership & Promotion Story Narrative",
        "input": "Your career progression, promotions received, and leadership milestones",
        "prompt": """You are a career narrative strategist and LinkedIn expert. I need help constructing a cohesive leadership story across my LinkedIn experience section that demonstrates clear career progression, growing impact, and leadership development.

My career progression:
- Role 1: [TITLE] at [COMPANY] — [DATES] — [1-2 KEY RESPONSIBILITIES]
- Role 2: [TITLE] at [COMPANY] — [DATES] — [1-2 KEY RESPONSIBILITIES]
- Role 3: [TITLE] at [COMPANY] — [DATES] — [1-2 KEY RESPONSIBILITIES]

Promotions / accelerated progression: [LIST ANY FORMAL PROMOTIONS AND WHY YOU RECEIVED THEM]
Leadership milestones: [e.g. first hire, first team, first P&L, first board presentation]
Target seniority I am aiming for: [e.g. Director / VP / C-suite / Partner]

Help me with the following:

1. LEADERSHIP ARC NARRATIVE: Write a 150-word narrative that tells the story of my career progression as a deliberate, ascending leadership journey — for use in my About section or cover letters.
2. PROGRESSION FRAMING: For each role transition, write 1-2 sentences that explicitly show WHY I was promoted or moved on (increasing scope, new challenge, business need, headhunted, etc.).
3. RESPONSIBILITY ESCALATION LANGUAGE: Provide specific phrases that linguistically demonstrate growth between roles:
   - From individual contributor to team lead
   - From team lead to manager
   - From manager to director
   - From director to VP/C-suite
4. SPONSORSHIP & INFLUENCE SIGNALS: How to signal that I had sponsors, mentors, and stakeholder trust without name-dropping inappropriately.
5. FUTURE-SIGNALLING: Write 2-3 sentences to add to my current role that signal readiness for the NEXT level of leadership.""",
        "pro_tips": [
            "Recruiters and headhunters are pattern-matching for consistent upward trajectory — make the progression undeniable.",
            "Showing scope expansion (more people, more budget, more geographies) is as powerful as title changes.",
            "Use the phrase 'promoted to' explicitly — do not make recruiters infer it."
        ]
    },
    {
        "id": 15,
        "section": "04 Experience & Accomplishments",
        "title": "Freelance & Consulting Experience Framer",
        "input": "Your freelance/consulting services, key clients (anonymised if needed), and outcomes delivered",
        "prompt": """You are a LinkedIn profile specialist who works with independent consultants and freelancers to present their varied, non-linear work history as a coherent and impressive professional narrative.

My freelance/consulting context:
- Type of work I do: [e.g. UX design / financial modelling / marketing strategy / executive coaching]
- How long I have been freelancing: [DURATION]
- Range of clients I have served: [e.g. 3-5 person startups to 500-person scale-ups / NHS / FTSE 100 / across 6 industries]
- Anonymised client examples: [e.g. a Series B fintech startup / a global consumer goods brand / a government health agency]
- Key outcomes I delivered: [OUTCOMES WITH METRICS WHERE POSSIBLE]
- My signature service or methodology: [WHAT YOU ARE KNOWN FOR]
- Why clients keep coming back or referring me: [YOUR RETENTION/REFERRAL STORY]

Design my LinkedIn experience section for my freelance/consulting period:

1. UMBRELLA ENTITY ENTRY: Create a compelling experience entry for my self-employed/consulting period that presents me as a credible independent professional, not a \"job hopper.\"
2. PROJECT SPOTLIGHTS (3-4 entries): Write individual experience entries for notable projects/clients (anonymised as needed) following the format:
   - Project title that describes the engagement type
   - One-line client context
   - 3-4 achievement bullets with outcomes
3. CREDIBILITY SIGNALS: What elements to include to compensate for the lack of a big brand name employer — publications, client testimonials, speaking, media mentions, certifications.
4. NARRATIVE BRIDGE: Write a 2-3 sentence explanation to include in my About section that positions my consulting portfolio as a deliberate choice, not a gap.
5. RED FLAG NEUTRALISATION: Address the 3 most common recruiter concerns about hiring a freelancer and provide language to pre-emptively address each in my profile.""",
        "pro_tips": [
            "Use a company name for your consulting practice — even 'Your Name Consulting' looks more credible than 'Self-Employed.'",
            "Client logos in your Featured section create instant social proof even when client names are confidential.",
            "Retainer clients and repeat engagements are powerful evidence of quality — mention them without naming clients."
        ]
    },
    {
        "id": 16,
        "section": "04 Experience & Accomplishments",
        "title": "Early Career & Internship Experience Enhancer",
        "input": "Your internship/early career roles, projects completed, and skills developed",
        "prompt": """You are a LinkedIn coach specialising in helping recent graduates and early career professionals (0-5 years experience) present their limited work history with maximum impact. You know that what seems \"too small to mention\" is often exactly what recruiters want to see.

My early career context:
- Degree/qualification: [YOUR DEGREE, SUBJECT, INSTITUTION, GRADE IF STRONG]
- Internships/placements: [LIST EACH WITH COMPANY, DURATION, AND WHAT YOU DID]
- Part-time jobs during studies: [ANY WORK EXPERIENCE]
- University projects or dissertation: [KEY ACADEMIC PROJECT]
- Extracurricular leadership: [SOCIETIES, SPORTS CAPTAIN, STUDENT UNION, VOLUNTEERING]
- Personal projects, side hustles, or self-directed learning: [ANYTHING RELEVANT]
- Target graduate role: [ROLE AND INDUSTRY YOU ARE APPLYING FOR]

For each experience entry, help me:

1. REFRAME THE EXPERIENCE: Transform humble-sounding work history into evidence of commercial awareness and professional competence.
2. SKILLS TRANSLATION: Map each experience to the top 5 skills that employers in [MY TARGET INDUSTRY] look for in graduates — with specific evidence from my history.
3. INITIATIVE AMPLIFICATION: Identify moments of proactivity, ownership, or going beyond the job description and write those up as compelling bullets.
4. ACADEMIC PROJECT ENTRY: Write a LinkedIn experience entry for my dissertation or major project as if it were a professional consulting engagement.
5. EXTRACURRICULAR TO PROFESSIONAL TRANSLATION: Reframe 3 extracurricular activities as evidence of commercial and leadership skills relevant to my target role.
6. GAPS STRATEGY: If I have limited experience, provide 5 specific things I can do in the next 30 days to add meaningful LinkedIn experience entries.""",
        "pro_tips": [
            "Your university project is real work experience — frame it that way.",
            "Part-time hospitality or retail work demonstrates communication, resilience, and customer focus — all highly valued.",
            "Volunteering leadership roles (president of a society, fundraising lead) are management experience."
        ]
    },
    {
        "id": 17,
        "section": "05 Skills, Endorsements & Keywords",
        "title": "Strategic Skills Section Architect",
        "input": "Your current skills list, target role, and industry",
        "prompt": """You are a LinkedIn search algorithm specialist and talent acquisition consultant. The Skills section is a critical ranking factor in LinkedIn Recruiter search — a poorly optimised skills list makes you invisible to the right people.

My context:
- Current role: [YOUR CURRENT ROLE]
- Target role or goal: [TARGET ROLE OR GOAL]
- Industry: [YOUR INDUSTRY]
- Current skills listed: [LIST YOUR CURRENT TOP 10 SKILLS OR PASTE YOUR FULL LIST]
- Years of experience: [YOUR YEARS]
- Seniority level: [e.g. Individual Contributor / Manager / Director / C-Suite]

Conduct a complete Skills Section Strategy including:

1. SKILLS AUDIT:
   - Which of my current skills are high value (keep and push for endorsements)
   - Which are generic/commodity (deprioritise or remove)
   - Which are missing entirely (must add)
2. SKILLS PRIORITISATION FRAMEWORK:
   Categorise all recommended skills into:
   - HARD SKILLS: Technical, tool-specific, certifiable skills (highest LinkedIn search weight)
   - SOFT/LEADERSHIP SKILLS: Interpersonal and management skills (secondary weight)
   - INDUSTRY KNOWLEDGE: Domain expertise signals (contextual weight)
3. TOP 3 PINNED SKILLS RECOMMENDATION:
   Which 3 skills should I pin at the top and why? These appear prominently on my profile.
4. ENDORSEMENT STRATEGY:
   - Which skills are most valuable to get endorsements for
   - A script to ask colleagues for targeted endorsements without feeling awkward (provide 3 variations)
5. SKILLS ASSESSMENT RECOMMENDATIONS:
   Which LinkedIn Skills Assessments should I take to earn a verified badge, and how do verified badges impact my search ranking?
6. FUTURE-SKILLS MAP:
   5 emerging skills in [MY INDUSTRY] I should start developing and adding to my profile in the next 12 months.

Deliver as a structured skills list I can implement immediately.""",
        "pro_tips": [
            "LinkedIn allows 50 skills maximum — treat every slot as valuable search real estate.",
            "Skills with LinkedIn Assessments badges rank higher in recruiter search results.",
            "Endorse others' skills strategically — many will reciprocate, boosting your own endorsement counts."
        ]
    },
    {
        "id": 18,
        "section": "05 Skills, Endorsements & Keywords",
        "title": "Skills Gap Analysis for Target Role",
        "input": "3-5 job descriptions for your target role (paste the key requirements)",
        "prompt": """You are a talent analytics expert and career development coach. I want to scientifically identify the gap between my current skill set and the requirements of my target role so I can close the gap strategically.

My current skills (please list all): [LIST ALL YOUR CURRENT SKILLS — BOTH HARD AND SOFT]

Target role job descriptions (paste the requirements sections from 3-5 real job postings):
JD 1: [PASTE REQUIREMENTS]
JD 2: [PASTE REQUIREMENTS]
JD 3: [PASTE REQUIREMENTS]

My industry: [INDUSTRY]
My current seniority: [LEVEL]
Target seniority: [LEVEL]

Perform a comprehensive skills gap analysis:

1. SKILLS FREQUENCY MAP: Analyse all 3 JDs and create a ranked list of skills by how frequently they appear — this reveals the non-negotiable requirements.
2. MY GAP MATRIX: Create a table with three columns:
   - Skills I have (and should highlight more)
   - Skills I partially have (and should develop/evidence better)
   - Skills I lack entirely (priority development areas)
3. PRIORITISED DEVELOPMENT PLAN:
   For my top 5 skill gaps, provide:
   - Fastest credible way to develop this skill (course, project, certification)
   - How long it realistically takes to reach \"mentionable\" level
   - Free and paid learning resources
   - How to evidence this skill on LinkedIn before I have formal experience
4. QUICK WINS: Which 3 skills from the JDs do I already have but am NOT showcasing effectively on my profile? Tell me exactly where and how to surface them.
5. PROFILE LANGUAGE ALIGNMENT: Identify 10 specific phrases or terminology from the JDs that I should incorporate into my LinkedIn headline, About section, and experience bullets.""",
        "pro_tips": [
            "Job descriptions are the most honest signal of what the market values right now.",
            "If the same skill appears in all 3 JDs, it is a hard requirement — prioritise it immediately.",
            "Online certifications (Google, Coursera, HubSpot, AWS) are legitimate and respected ways to close skill gaps fast."
        ]
    },
    {
        "id": 19,
        "section": "05 Skills, Endorsements & Keywords",
        "title": "Endorsement Request Message Crafting",
        "input": "The name and relationship of the person you want to ask, and the skill you want endorsed",
        "prompt": """You are a professional communication coach and LinkedIn networking expert. I need to request skill endorsements from professional contacts in a way that feels natural, personalised, and mutually beneficial — not transactional or awkward.

Context for each request:
Person 1:
- Name and relationship: [NAME — e.g. former manager, colleague, client, collaborator]
- How long I worked with them: [DURATION]
- Specific project or context we worked on together: [CONTEXT]
- Skill I want them to endorse: [SKILL]

Person 2:
- Name and relationship: [NAME]
- How long I worked with them: [DURATION]
- Specific context: [CONTEXT]
- Skill I want them to endorse: [SKILL]

For each person, write:

1. A LinkedIn MESSAGE (under 300 characters for ease): Casual, warm, specific to our relationship, with a direct but low-pressure ask.
2. AN EXTENDED MESSAGE (under 150 words): For relationships where a more personal message is appropriate, including a reminder of what we worked on together.
3. A RECIPROCAL OFFER: A genuine offer to endorse their skills in return — which 2-3 of their skills I should proactively endorse first before asking.
4. FOLLOW-UP MESSAGE: If they don't respond in 2 weeks, a polite, non-pushy follow-up.

BONUS: Write me a general endorsement request template I can personalise quickly for any contact, with [BRACKETS] for the parts I need to customise.

Also provide: A guide to LinkedIn etiquette for endorsement requests — dos and don'ts.""",
        "pro_tips": [
            "Always endorse someone's skills first before asking them to endorse yours.",
            "Be specific about WHICH skill you want endorsed — vague requests get ignored.",
            "Former managers endorsing you for leadership skills carry 5x more weight than peer endorsements."
        ]
    },
    {
        "id": 20,
        "section": "05 Skills, Endorsements & Keywords",
        "title": "LinkedIn Search Ranking Optimiser",
        "input": "Your target search terms and current profile structure",
        "prompt": """You are a LinkedIn SEO expert who understands how the LinkedIn algorithm indexes and ranks profiles in search results. I want to systematically improve my profile's ranking for the specific searches that matter most to me.

My goals:
- Primary search terms I want to rank for: [TERM 1], [TERM 2], [TERM 3]
- Type of searcher I want to attract: [e.g. talent recruiters at Big 4 consulting / marketing directors at Series B startups / conference event organisers]
- My current headline: [YOUR HEADLINE]
- My current job title: [YOUR CURRENT JOB TITLE]
- Geography I want to rank in: [e.g. UK-wide / Greater London / APAC / Remote/Global]

Provide a comprehensive LinkedIn Search Optimisation Guide:

1. HOW LINKEDIN RANKS PROFILES: Explain the key ranking factors (profile completeness, keyword placement, connection degree, activity level, engagement rate) and which I can impact most quickly.
2. KEYWORD PLACEMENT HIERARCHY:
   Rank these sections from highest to lowest SEO impact for my target search terms:
   Headline > Job title > About > Skills > Experience > Education > Certifications
   And advise how many times each target keyword should ideally appear across my profile.
3. PROFILE FIELD OPTIMISATION CHECKLIST:
   For every major profile field, give me the exact character limit, the optimal keyword strategy, and a specific example for my target terms.
4. ACTIVITY SIGNALS: What LinkedIn activities improve search ranking (posting frequency, connection growth rate, engagement) with specific weekly targets.
5. OPEN TO WORK / OPEN TO OPPORTUNITIES:
   Should I use the \"Open to Work\" frame or the less visible \"recruiter-only\" setting for my goal? Explain the trade-offs.
6. LOCATION STRATEGY:
   How to optimise my location field for maximum search visibility in my target markets.
7. 48-HOUR QUICK WINS: List 10 profile changes I can make in the next 48 hours that will meaningfully improve my search ranking.""",
        "pro_tips": [
            "LinkedIn's algorithm uses first-degree connections as a ranking booster — connecting with people in your target industry matters.",
            "Your profile must be set to 'Public' for maximum search visibility.",
            "Posting consistently (3+ times per week) is one of the fastest ways to boost profile ranking."
        ]
    },
    {
        "id": 21,
        "section": "06 Recommendations",
        "title": "Recommendation Request Strategy",
        "input": "Your career goals and the relationships you have available to ask",
        "prompt": """You are a LinkedIn personal branding expert and professional communication strategist. Recommendations are the most trusted social proof on LinkedIn — yet most professionals either have none or have generic ones that do not move the needle. I need a complete recommendation acquisition strategy.

My context:
- Current career goal: [e.g. seeking director-level roles / building consulting business / transitioning to new industry]
- Target roles/clients: [SPECIFIC TARGET]
- Industry: [YOUR INDUSTRY]
- My strongest professional relationships available to ask:
  * Former manager 1: [NAME, TITLE, RELATIONSHIP CONTEXT]
  * Former manager 2: [NAME, TITLE, RELATIONSHIP CONTEXT]
  * Peer/colleague: [NAME, TITLE, RELATIONSHIP CONTEXT]
  * Client/stakeholder: [NAME, TITLE, RELATIONSHIP CONTEXT]
  * Report/team member: [NAME, TITLE, RELATIONSHIP CONTEXT]

Provide:

1. RECOMMENDATION PORTFOLIO STRATEGY:
   What combination of recommenders creates the most credible and balanced profile?
   (Upward recommendations vs peer vs client vs downward — optimal mix for my goal)
2. PRIORITISED ASK LIST:
   Rank my relationships in order of who I should ask first and why, based on the trust signal each would send to my target audience.
3. PERSONALISED REQUEST MESSAGES (for each person on my list):
   - A LinkedIn message under 500 words that:
     * Reconnects authentically before making the ask
     * Explains specifically WHY their recommendation matters
     * Provides a \"cheat sheet\" of 3-4 talking points or specific projects/achievements to mention
     * Makes it as easy as possible for them (short, clear brief, no pressure)
     * Offers something of value in return
4. BRIEFING TEMPLATE: A one-page brief I can send to recommenders covering exactly what to say to make their recommendation maximally impactful for my specific goal.
5. GRACEFUL FOLLOW-UP: A sequence of 2 follow-up messages if they do not respond in 1 week and 3 weeks.""",
        "pro_tips": [
            "Provide your recommenders with a bullet-point brief of what to mention — it makes their job easier and the result better.",
            "Aim for 3-5 recommendations minimum, with at least 2 from managers or senior stakeholders.",
            "Recommendations from clients carry extraordinary weight for consultants and freelancers."
        ]
    },
    {
        "id": 22,
        "section": "06 Recommendations",
        "title": "Ghost-Write a Recommendation for Someone Else",
        "input": "The person's name, role, and your key memories of working with them",
        "prompt": """You are a professional business writer specialising in recommendations and testimonials. Someone in my network has asked me to write a recommendation for them (or I want to proactively write one). I want to produce something genuinely powerful — not the typical generic praise that means nothing.

Person I am recommending:
- Their name: [NAME]
- Their role when we worked together: [ROLE]
- How we worked together: [CONTEXT — e.g. they were my direct report / I was their client / we co-led a project]
- Duration of working relationship: [DURATION]
- Their top 3 strengths I witnessed: [STRENGTH 1, STRENGTH 2, STRENGTH 3]
- Specific situation or project I can reference: [A SPECIFIC STORY OR EXAMPLE]
- The outcome they achieved: [RESULT WITH METRICS IF POSSIBLE]
- What makes them genuinely different from others in their field: [DIFFERENTIATOR]
- What I would tell a mutual colleague privately about hiring them: [YOUR HONEST PRIVATE OPINION]
- The type of role they are seeking: [TARGET ROLE — so I can write toward that]

Write 3 versions of a LinkedIn recommendation:

VERSION 1 — Concise Impact (150-200 words): Short, punchy, metric-led
VERSION 2 — Story-Driven (250-300 words): Narrative format with a specific project story at its core
VERSION 3 — Character-Led (200-250 words): Focuses on unique qualities and cultural contribution

For each version:
- Open with a strong, specific claim (not \"I had the pleasure of working with...\")
- Include at least one specific, memorable story or anecdote
- Quantify the impact wherever possible
- End with an unconditional endorsement
- Flag 3 keywords relevant to their target role that are included""",
        "pro_tips": [
            "The best recommendations open with a specific claim, not 'I had the pleasure of...' — that opener is immediately forgettable.",
            "One vivid, specific story is worth more than five generic compliments.",
            "Always include the person's full name and the target audience (hiring managers in X field) in your mental framing — it sharpens the language."
        ]
    },
    {
        "id": 23,
        "section": "06 Recommendations",
        "title": "Recommendation Response & Gratitude Message",
        "input": "The recommendation you received and your relationship with the person",
        "prompt": """You are a professional communication and relationship management expert. I have received a LinkedIn recommendation and want to respond in a way that deepens the relationship, expresses genuine gratitude, and keeps the professional door open — not just with a generic \"thanks so much!\"

The recommendation I received:
[PASTE THE FULL RECOMMENDATION TEXT HERE]

Recommender context:
- Name and relationship: [NAME — e.g. former manager, client, mentor]
- Why this recommendation matters to me: [YOUR HONEST FEELING]
- Current status of our relationship: [e.g. still in regular contact / drifted apart / occasional check-in]
- How this recommendation will help me: [YOUR GOAL IT SUPPORTS]

Write:

1. A THANK-YOU MESSAGE for LinkedIn (under 300 characters for notification visibility)
2. A PERSONAL MESSAGE (under 150 words) via LinkedIn InMail or message:
   - Specific gratitude for what they wrote (quote a phrase from the recommendation)
   - Why it means something to you personally
   - An authentic update on what you are working on now
   - A genuine offer of value or support for them
   - An open door for staying in connection
3. AN EMAIL VERSION (if we have an email relationship): Slightly longer, warmer, more personal
4. A LINKEDIN POST RESPONSE (optional): A short, tasteful public acknowledgement post (under 200 words) celebrating the recommendation and the relationship — that also serves as subtle social proof for your network
5. A RELATIONSHIP MAINTENANCE PLAN: 3-4 specific ways to continue adding value to this person's career over the next 12 months to keep the relationship warm.""",
        "pro_tips": [
            "Responding to a recommendation is also an opportunity to strengthen a dormant professional relationship.",
            "Quoting a specific phrase from the recommendation in your reply shows you actually read and valued it.",
            "Offer a reciprocal recommendation proactively — do not wait to be asked."
        ]
    },
    {
        "id": 24,
        "section": "07 Featured Section & Media",
        "title": "Featured Section Content Strategy",
        "input": "Your career goal, best work samples, and any existing content",
        "prompt": """You are a LinkedIn personal branding expert who understands that the Featured section is prime digital real estate — a visual portfolio that tells your story before someone reads a single word of your profile.

My context:
- Career goal: [e.g. attract clients / land senior role / build thought leadership / showcase creative work]
- Industry: [YOUR INDUSTRY]
- Content I could potentially feature:
  * Articles I have written: [LIST ANY]
  * Projects or case studies: [LIST ANY]
  * Media coverage or press: [LIST ANY]
  * Presentations or talks: [LIST ANY]
  * Company campaigns I led: [LIST ANY]
  * Portfolio/website: [URL IF APPLICABLE]
  * LinkedIn posts with high engagement: [DESCRIBE ANY]
  * Certifications or awards: [LIST ANY]

Design my Featured Section Strategy:

1. CONTENT AUDIT: From everything I listed, rank the top 5 items by impression impact for my specific goal, with justification.
2. FEATURED ITEM BRIEFS: For my top 5 items, write:
   - A Featured item headline (max 255 characters) — the visible title
   - A Featured item description (max 500 characters) — the preview text
   - A thumbnail description: what the thumbnail image should look like for maximum scroll-stop power
3. CREATION ROADMAP: For any featured item I don't have yet but should, provide a brief (100-word) content creation guide for how to create it in under 2 hours.
4. ORDERING LOGIC: Explain the optimal order to arrange my 5 featured items for maximum impact on my target audience's first impression.
5. REFRESH SCHEDULE: How frequently should I update each type of Featured item, and what should I add or replace as my career evolves?""",
        "pro_tips": [
            "Your Featured section should function as a mini-portfolio — not a graveyard of old articles.",
            "A custom banner image for a featured link gets significantly more clicks than LinkedIn's auto-generated preview.",
            "Video content in Featured sections gets 5x more profile dwell time than text articles."
        ]
    },
    {
        "id": 25,
        "section": "07 Featured Section & Media",
        "title": "30-Day LinkedIn Content Calendar",
        "input": "Your expertise areas, target audience, and content comfort level",
        "prompt": """You are a LinkedIn content strategy expert who has grown multiple thought leadership accounts to 50,000+ followers. I need a complete, ready-to-execute 30-day LinkedIn content calendar that builds my authority and grows my audience without taking over my life.

My context:
- Industry and expertise: [YOUR INDUSTRY AND TOP 3 EXPERTISE AREAS]
- Target audience: [WHO I WANT TO ATTRACT ON LINKEDIN]
- Content goal: [e.g. generate leads / attract job offers / build speaking profile / grow to 5K followers]
- Current follower count: [YOUR COUNT]
- Time I can dedicate: [e.g. 30 minutes per day / 3 hours per week]
- Content comfort zone: [e.g. comfortable writing, nervous about video, love storytelling]
- My opinions/contrarian views (optional): [ANY TOPICS WHERE YOU HAVE A STRONG PERSPECTIVE]

Create a 30-day content calendar:

For EACH of the 30 days, provide:
- Day number and posting day (Mon/Tue/Wed/Thu/Fri — avoid weekends)
- Post format: Text / Carousel / Poll / Video script / Article / Document / Image
- Post theme/category from a rotating mix of: [Expertise showcase / Personal story / Industry insight / Hot take / Behind-the-scenes / Case study / Practical tip / Community engagement / Celebration / Curated resource]
- Full post hook (first line — the scroll-stopper)
- 3-bullet content outline (so I can write the full post in under 20 minutes)
- Optimal posting time for my target audience's timezone
- Call to action for that specific post
- Estimated engagement type this post will drive (comments / shares / profile views / connection requests)

BONUS: Provide 5 evergreen post templates I can reuse with minor customisation.""",
        "pro_tips": [
            "The first line of your post is the only thing people see before clicking 'see more' — make it impossible to ignore.",
            "Posting 3-4 times per week consistently beats posting 10 times one week and nothing the next.",
            "Posts that ask genuine questions get 2-3x more comments — comments are the highest-value engagement signal."
        ]
    },
    {
        "id": 26,
        "section": "08 Content Strategy & Posting",
        "title": "Viral Post Anatomy & Hook Generator",
        "input": "A topic or experience you want to write about",
        "prompt": """You are a LinkedIn virality expert who has analysed thousands of high-performing posts and can identify the exact structural and psychological elements that make a LinkedIn post reach 10,000+ views. I have a topic I want to write about and need help crafting it for maximum reach and engagement.

My topic: [DESCRIBE WHAT YOU WANT TO WRITE ABOUT]
My perspective/angle: [YOUR UNIQUE TAKE OR EXPERIENCE]
Target audience: [WHO I WANT TO REACH]
Desired outcome: [e.g. comments / shares / profile visits / message requests / job applications]
My industry: [YOUR INDUSTRY]

Provide:

1. HOOK GENERATOR — 10 hook variations for my topic using these proven hook formulas:
   a. Controversial statement hook (\"Hot take: [your opinion]\")
   b. Story hook (\"3 years ago, I...\")
   c. Curiosity gap hook (\"What nobody tells you about [topic]\")
   d. Specific number hook (\"7 lessons from [experience]\")
   e. Failure/mistake hook (\"I failed at X. Here is what I learnt\")
   f. Counterintuitive hook (\"Stop doing [common advice]. Do this instead\")
   g. Before/after hook
   h. Question hook
   i. Bold claim hook
   j. Empathy hook (\"If you have ever felt [emotion]...\")
2. FULL POST STRUCTURE for my TOP 3 hooks:
   - Hook (1-2 lines)
   - Bridge/context (2-3 lines)
   - Body (5-8 punchy lines with line breaks)
   - Landing/insight (the \"so what\")
   - Call to action
   - Relevant hashtags (5-8, specific to my industry)
3. TIMING STRATEGY: Best day and time to post this type of content for my target audience.
4. ENGAGEMENT ACTIVATION: What to do in the first 60 minutes after posting to maximise the algorithm's distribution.""",
        "pro_tips": [
            "LinkedIn's algorithm prioritises posts that get engagement in the first hour — engage with your own post's comments immediately.",
            "3-5 short sentences per paragraph. No long blocks. White space = readability = engagement.",
            "Hashtags go at the end. Never in the body of the post. Use 3-5 niche hashtags over generic ones."
        ]
    },
    {
        "id": 27,
        "section": "08 Content Strategy & Posting",
        "title": "Thought Leadership Article Blueprint",
        "input": "Your opinion on an industry topic and your key argument",
        "prompt": """You are a thought leadership content strategist and business writer. I want to publish a LinkedIn Article (long-form) that positions me as a genuine expert voice in [MY INDUSTRY], not just another person sharing other people's ideas.

My details:
- Industry and niche: [YOUR INDUSTRY AND SPECIFIC NICHE]
- Topic I want to write about: [TOPIC]
- My unique perspective or argument: [WHAT DO YOU ACTUALLY THINK — YOUR REAL OPINION]
- Evidence or experience I have to back it up: [DATA, STORIES, OR PROFESSIONAL EXPERIENCE]
- Who I want to reach: [TARGET READER]
- What I want them to think/feel/do after reading: [DESIRED OUTCOME]
- Tone: [e.g. authoritative / conversational / provocative / empathetic]
- Target word count: [1,000 / 1,500 / 2,000 words]

Produce a complete article blueprint:

1. SEO-OPTIMISED HEADLINE: 5 headline options with estimated click-through appeal
2. ARTICLE STRUCTURE (full outline):
   - Introduction (hook + thesis + why this matters now)
   - Section 1: [title] — key argument + evidence
   - Section 2: [title] — deepening/complicating the argument
   - Section 3: [title] — practical implications or case study
   - Section 4: [title] — addressing counter-arguments (builds credibility)
   - Conclusion: synthesis + memorable close + call to action
3. OPENING PARAGRAPH (fully written, 100-150 words): A strong, gripping introduction that makes the reader immediately want to read on.
4. DATA & RESEARCH PROMPTS: 5 specific statistics or research points that would strengthen my argument (I will find the actual data).
5. PULL QUOTES: 5 memorable, quotable sentences from within the article concept.
6. DISTRIBUTION PLAN: How to maximise the reach of this article after publishing (cross-posting, repurposing, outreach).""",
        "pro_tips": [
            "Articles with a clear, specific argument (rather than information dumping) generate 4x more engagement.",
            "LinkedIn Articles rank in Google search — optimise your headline for SEO, not just LinkedIn.",
            "Share your article in relevant LinkedIn Groups for 3-5x the organic reach."
        ]
    },
    {
        "id": 28,
        "section": "09 Network Growth & Outreach",
        "title": "Strategic Connection Request Templates",
        "input": "The person you want to connect with and why",
        "prompt": """You are a LinkedIn networking expert and professional communication strategist. A LinkedIn connection request has only 300 characters — every word must be purposeful. Generic requests (\"I'd like to add you to my network\") are ignored. I need high-conversion connection request templates for different networking scenarios.

My context:
- My name and role: [YOUR NAME AND ROLE]
- My goal for connecting: [e.g. learn from them / explore job opportunities / potential collaboration / industry knowledge sharing / client relationship]
- Industry: [YOUR INDUSTRY]

Write personalised connection request templates for these 8 scenarios (each under 300 characters):

1. Connecting with a recruiter at a company I want to work for
2. Connecting with a potential client or prospect
3. Connecting after meeting at a networking event or conference
4. Connecting with a thought leader I admire but have never met
5. Connecting with a fellow alumni from my university or previous company
6. Reconnecting with a former colleague I have lost touch with
7. Connecting with a mutual connection referral
8. Connecting with someone whose article or post I found valuable

For each template:
- Write the primary version (300 characters max)
- Write a follow-up message to send once connected (under 150 words) — the \"soft introduction\" that builds the relationship before any ask
- Rate the personalisation level required: LOW (template usable as-is) / MEDIUM (replace 2-3 details) / HIGH (research needed)

BONUS: Write a 3-message nurture sequence for my highest-priority networking goal.""",
        "pro_tips": [
            "Always personalise the first line of a connection request — reference something specific you have in common.",
            "Never pitch in the connection request message — it destroys trust before the relationship begins.",
            "Premium LinkedIn members can see who viewed their profile — viewing before requesting shows genuine interest."
        ]
    },
    {
        "id": 29,
        "section": "09 Network Growth & Outreach",
        "title": "LinkedIn DM Outreach Sequence Builder",
        "input": "Your outreach goal and target person profile",
        "prompt": """You are a LinkedIn outreach specialist and sales communication expert. You understand that cold LinkedIn DMs fail because they ask too much too soon. I need a multi-touch outreach sequence that builds genuine rapport before making any ask.

My outreach context:
- My goal: [e.g. request an informational interview / pitch my consulting services / ask for a referral / invite to collaborate / request mentorship]
- My name and role: [NAME AND ROLE]
- Target person description: [e.g. Head of Product at a Series C fintech / Senior Partner at a Big 4 firm / CMO at a mid-size ecommerce brand]
- What I offer them (always think reciprocity): [WHAT VALUE CAN YOU BRING TO THIS PERSON]
- Common ground I can reference: [e.g. same industry, followed their content, mutual connection, same university, attended same event]
- My timeline: [e.g. I need a response within 2 weeks / no urgency]

Design a 5-touch outreach sequence:

TOUCH 1 — CONNECTION REQUEST (Day 1): 300 characters. Personal, warm, no ask.
TOUCH 2 — WELCOME MESSAGE (Day 3 after connecting): 80-100 words. Introduce yourself, reference common ground, add a compliment that shows you know their work. Zero ask.
TOUCH 3 — VALUE-ADD MESSAGE (Day 7): 100-120 words. Share a resource, insight, or idea genuinely relevant to THEM (not you). Still no ask.
TOUCH 4 — SOFT ASK (Day 14): 120-150 words. Make a specific, easy, low-commitment ask tied to the value you have already provided.
TOUCH 5 — FINAL FOLLOW-UP (Day 21, if no response): 60-80 words. Graceful, no pressure, leaves door open.

For each touch: provide the message, the strategic intent, and the psychological principle at work (reciprocity, social proof, curiosity, liking, authority).""",
        "pro_tips": [
            "The rule: give twice before you ask once. Add value before making any request.",
            "Reference specific content they have created — it shows you did your homework.",
            "If someone does not respond after 5 touches, move on gracefully — persistent outreach damages your reputation."
        ]
    },
    {
        "id": 30,
        "section": "09 Network Growth & Outreach",
        "title": "LinkedIn Group Strategy",
        "input": "Your industry, expertise, and network growth goal",
        "prompt": """You are a LinkedIn community and networking strategy expert. LinkedIn Groups remain one of the most underutilised growth channels on the platform. I want a complete strategy for using Groups to grow my network, establish authority, and generate inbound opportunities.

My context:
- Industry and niche: [YOUR INDUSTRY AND SPECIFIC NICHE]
- Expertise I can contribute: [YOUR AREA OF KNOWLEDGE]
- Network growth goal: [e.g. connect with 500 new professionals in my field / generate 5 new client leads / build speaking profile]
- Time available: [e.g. 30 minutes per week]
- Current LinkedIn following: [YOUR COUNT]

Provide a LinkedIn Groups Strategy covering:

1. GROUP DISCOVERY FRAMEWORK:
   - How to identify the highest-value LinkedIn Groups in my niche (criteria: member quality over quantity, engagement level, admin activity)
   - 5 specific search strategies to find the best groups
   - Red flags that indicate a low-quality or spammy group
2. PORTFOLIO OF GROUPS:
   Based on my context, recommend the optimal mix of groups:
   - 2-3 large industry groups (awareness building)
   - 2-3 niche groups (genuine authority building)
   - 1-2 target audience groups (where my ideal clients/employers gather)
3. CONTRIBUTION STRATEGY:
   - The 70/20/10 rule for group content (70% helpful, 20% collaborative, 10% self-promotional)
   - 5 types of posts that consistently generate engagement in professional groups
   - How to start and dominate a thread
   - The 3 types of comments that build authority vs the 3 that diminish it
4. SHOULD I CREATE MY OWN GROUP?
   Provide a decision framework with pros and cons for my specific situation.
5. WEEKLY GROUP ROUTINE: A precise 30-minute weekly routine using LinkedIn Groups to build meaningful relationships.""",
        "pro_tips": [
            "Quality contributions in 3 focused groups beats passive membership in 30.",
            "Responding to every comment on your group post within 24 hours signals authority and builds relationships.",
            "Group admins are powerful relationships — engaging directly with them opens doors to moderation and visibility."
        ]
    },
    {
        "id": 31,
        "section": "09 Network Growth & Outreach",
        "title": "Alumni Network Activation Plan",
        "input": "Your universities, previous employers, and networking objective",
        "prompt": """You are a professional networking strategist who specialises in reactivating and leveraging alumni networks — one of the most trusted and underutilised assets in any professional's network.

My alumni assets:
- Universities attended: [UNIVERSITY 1], [UNIVERSITY 2 if applicable]
- Years attended: [DATES]
- Degree(s): [SUBJECT AND QUALIFICATION LEVEL]
- Previous employers with strong alumni communities: [COMPANY 1, COMPANY 2, COMPANY 3]
- Years at each: [DATES]

My networking objective: [e.g. find a new job / generate freelance leads / find co-founders / find mentors / build a peer advisory group]

Target type of alumni I want to connect with: [e.g. alumni now working in specific industry / alumni at specific companies / alumni at specific seniority levels]

Provide a complete Alumni Network Activation Plan:

1. ALUMNI SEARCH STRATEGY on LinkedIn:
   Step-by-step instructions to find and filter the most relevant alumni using LinkedIn's Alumni Search tool.
2. OUTREACH PERSONALISATION FRAMEWORK:
   How the alumni bond works psychologically, and how to leverage shared history without being manipulative.
3. CONNECTION REQUEST + FIRST MESSAGE TEMPLATES:
   - Template for university alumni you have never met
   - Template for a former colleague you have not spoken to in 2+ years
   - Template referencing a shared experience or time period
4. ALUMNI COFFEE CHAT PROTOCOL:
   A complete guide for the 30-minute virtual coffee chat — what to ask, what to say, what to offer, and how to follow up.
5. RECIPROCITY PLAN:
   How to give back to your alumni networks in ways that increase your visibility and build goodwill systematically (mentoring, speaking, referring, endorsing).
6. 90-DAY ALUMNI NETWORK ACTIVATION CALENDAR:
   A week-by-week plan to reactivate your alumni networks with specific, time-boxed actions.""",
        "pro_tips": [
            "Alumni share an immediate trust bond — response rates to alumni outreach are 5x higher than cold outreach.",
            "LinkedIn's 'Alumni' tool (on your university's page) lets you filter by graduation year, location, industry, and company — use it aggressively.",
            "Offer to be a resource FIRST. 'I would love to share what I know about X with fellow alumni' generates far more goodwill than 'I am looking for advice.'"
        ]
    },
    {
        "id": 32,
        "section": "10 Job Search & Applications",
        "title": "Job Application Profile Customisation Guide",
        "input": "A specific job description and your current profile summary",
        "prompt": """You are a LinkedIn and recruitment specialist with deep knowledge of how applicant tracking systems (ATS) and LinkedIn Recruiter work. I am applying for a specific job and want to maximise my chances by customising my LinkedIn profile to mirror the language and priorities of this specific role.

Target job details:
- Job title: [JOB TITLE]
- Company: [COMPANY NAME]
- Job description (paste the full JD or key sections): [PASTE JD HERE]
- My current LinkedIn headline: [YOUR HEADLINE]
- My current About section (first 300 characters): [YOUR ABOUT SUMMARY]
- My most relevant experience entries (briefly): [SUMMARISE 2-3 ROLES]

Provide a Profile Customisation Plan for this specific application:

1. JD KEYWORD EXTRACTION:
   Identify the 15 most important keywords from the JD — hard skills, soft skills, industry terms, and cultural signals. Flag which are already in my profile and which need to be added.
2. HEADLINE CUSTOMISATION:
   Write a customised headline that incorporates the JD's exact language while remaining authentic. (Note: This should be changed back after your application if it is very specific.)
3. ABOUT SECTION OPENING HOOK:
   Rewrite my About section's first 3 sentences to speak directly to what this employer needs.
4. EXPERIENCE BULLET PRIORITISATION:
   For my most recent 2-3 roles, reorder and rewrite 3 bullets per role to directly answer the job requirements using the job's exact terminology.
5. SKILLS ALIGNMENT:
   Which skills from the JD should I immediately add/pin to my Skills section before applying?
6. FEATURED SECTION ADJUSTMENT:
   Should I add or reorder anything in my Featured section to speak to this specific company's values and needs?
7. RECRUITER BAIT: One additional, specific action I can take on LinkedIn in the 24 hours before applying to increase the probability of a recruiter noticing my profile.""",
        "pro_tips": [
            "Mirror the JD's exact terminology — 'stakeholder management' and 'stakeholder engagement' are different keywords to the algorithm.",
            "Visit the company's LinkedIn page and click 'See all employees' — identify who the hiring manager might be and view their profile (they will often get a notification).",
            "Comment meaningfully on recent company posts before applying — it shows genuine interest and builds brand recognition."
        ]
    },
    {
        "id": 33,
        "section": "10 Job Search & Applications",
        "title": "Open to Work Strategy & Messaging",
        "input": "Your target roles, preferred location, and whether you are currently employed",
        "prompt": """You are a LinkedIn job search strategist and career coach who understands the nuances of signalling job availability without damaging your professional brand or alerting your current employer inappropriately.

My situation:
- Current employment status: [Employed / Unemployed / Contract ending / Considering options]
- Target role(s): [LIST 2-3 SPECIFIC ROLES]
- Target industries: [1-3 INDUSTRIES]
- Location preferences: [LOCATION + OPEN TO REMOTE? Y/N]
- Seniority level: [e.g. Manager / Director / Senior Individual Contributor]
- Timeline: [e.g. actively looking now / open to the right opportunity / exploring in 3-6 months]
- Confidentiality need: [HIGH — must hide from current employer / LOW — openly job searching]

Provide a complete Open to Work Strategy:

1. OPEN TO WORK vs RECRUITERS ONLY:
   Given my confidentiality needs, which setting should I use and why? What are the exact privacy implications of each?
2. OPEN TO WORK HEADLINE OPTIMISATION:
   Write 3 versions of my headline for the \"active job seeker\" phase:
   - Confidential version (no direct signals, keyword-optimised for search)
   - Semi-visible version (subtle signals to those in the know)
   - Fully open version (maximum recruiter visibility)
3. JOB ALERT SETUP GUIDE:
   The exact settings and search operators to set up LinkedIn Job Alerts that surface only the highest-quality, most relevant opportunities (and filter out spam).
4. RECRUITER MAGNET ACTIONS:
   10 specific LinkedIn actions I can take this week to dramatically increase the number of recruiter InMails I receive.
5. INBOUND RECRUITER MESSAGE FILTERS:
   How to quickly evaluate whether a recruiter InMail is worth responding to (5-point checklist) and a polite response template for low-quality outreach.
6. PROACTIVE OUTREACH PLAN:
   A 2-week targeted outreach plan to hiring managers and talent acquisition professionals at my top 5 target companies.""",
        "pro_tips": [
            "The 'Open to Work' green frame reduces recruiter friction significantly — use it if your confidentiality risk is low.",
            "Recruiter-only mode is visible to LinkedIn Recruiter users (paid) but NOT your current employer unless they pay for Recruiter.",
            "Updating your profile triggers LinkedIn to resurface you in recruiter searches — small edits weekly help maintain visibility."
        ]
    },
    {
        "id": 34,
        "section": "10 Job Search & Applications",
        "title": "Informational Interview Outreach Script",
        "input": "The person you want to interview, their role, and your career goal",
        "prompt": """You are a career development and professional networking coach who specialises in the art of the informational interview — one of the highest-ROI activities in any job search. I want to reach out to professionals for career conversations that generate insider knowledge, referrals, and opportunity.

My context:
- My background: [BRIEF SUMMARY — 2 SENTENCES]
- My career goal: [WHAT YOU ARE TRYING TO ACHIEVE]
- Target person: [NAME, ROLE, COMPANY — or type of person if no specific individual yet]
- What I specifically want to learn from them: [3-5 SPECIFIC QUESTIONS YOU HAVE]
- Any common ground: [SHARED CONNECTION, UNIVERSITY, INDUSTRY EXPERIENCE, THEIR CONTENT YOU FOLLOW]
- Why them specifically: [WHAT MAKES THEM THE RIGHT PERSON TO SPEAK WITH]

Create a complete Informational Interview System:

1. OUTREACH MESSAGE (LinkedIn DM, under 150 words):
   - Open with specific context showing you know their work
   - Clearly state your purpose without being presumptuous
   - Make the ask specific and easy (20-30 minute Zoom/call, offer to come to them, be flexible)
   - Signal that you are not asking them to get you a job
2. FOLLOW-UP IF NO RESPONSE (Day 10): Short, graceful, different angle.
3. INFORMATIONAL INTERVIEW QUESTION SET (15 questions):
   Organised into: Career journey questions / Role and industry insight questions / Culture and company questions / Advice-seeking questions / Transition questions (if career changing)
4. THE GOLDEN QUESTION: One powerful closing question that almost always yields a referral or next introduction.
5. POST-CONVERSATION FOLLOW-UP EMAIL/MESSAGE:
   - Sent within 24 hours
   - References specific advice they gave
   - Includes value you promised or found for them
   - Clear, humble next step ask
6. RELATIONSHIP MAINTENANCE: How to stay on their radar without being annoying over the next 6 months.""",
        "pro_tips": [
            "Never ask for a job in an informational interview — it poisons the well and makes people reluctant to take the call.",
            "Prepare 2-3 specific, intelligent questions that show deep research — it leaves a lasting impression.",
            "The best ending: 'Is there anyone else you would recommend I speak with?' — this is how networks compound."
        ]
    },
    {
        "id": 35,
        "section": "10 Job Search & Applications",
        "title": "LinkedIn Profile for Executive & C-Suite Roles",
        "input": "Your C-suite target role, board experience, and P&L scope",
        "prompt": """You are an executive personal branding expert and C-suite career advisor who has helped dozens of executives land board positions, C-suite roles, and non-executive directorships. Executive LinkedIn profiles require a fundamentally different strategy from mid-level profiles.

My executive context:
- Target role(s): [e.g. CFO / Chief Revenue Officer / Board NED / Managing Director]
- Current role and company: [YOUR CURRENT ROLE]
- P&L or budget scope: [e.g. £50M revenue / $200M budget managed]
- Team leadership scale: [e.g. 500 direct and indirect reports across 3 countries]
- Major business transformations led: [e.g. 2 acquisitions / digital transformation / turnaround / IPO]
- Board and advisory experience: [LIST ANY]
- Notable achievements (top 5 with metrics): [LIST]
- Networks and associations I belong to: [e.g. IoD / WEF / industry bodies]
- What type of organisation am I targeting: [e.g. Private equity-backed / FTSE 100 / NHS / NGO / Startup]

Design an executive-level LinkedIn strategy covering:

1. EXECUTIVE POSITIONING STATEMENT: A 2-sentence board-ready positioning statement that defines my leadership identity, the scale at which I operate, and the transformational value I deliver.
2. EXECUTIVE HEADLINE (5 variations): Headlines that signal gravitas, scope, and specificity without overselling.
3. EXECUTIVE ABOUT SECTION (full draft, 600-800 words): Written in authoritative third-person or strong first-person; focuses on enterprise impact, vision leadership, and cultural change; includes legacy statements.
4. BOARD READINESS SIGNALS: What specific profile elements signal readiness for NED/board positions specifically.
5. WHAT EXECUTIVE PROFILES MUST NEVER DO: 7 common mistakes that undermine executive credibility on LinkedIn.
6. EXECUTIVE THOUGHT LEADERSHIP STRATEGY: The exact type of content C-suite leaders should post (and avoid) to build peer-level credibility.""",
        "pro_tips": [
            "Executive profiles should feel like a Wall Street Journal profile, not a CV — lean on narrative, legacy, and vision.",
            "Headhunters searching for board candidates filter by scope keywords: 'P&L ownership', 'enterprise-wide', 'multi-market' — include these explicitly.",
            "An executive with no LinkedIn presence is increasingly considered a liability — even minimal activity signals engagement with the business world."
        ]
    },
    {
        "id": 36,
        "section": "11 Analytics & Continuous Optimisation",
        "title": "LinkedIn Analytics Interpretation & Action Plan",
        "input": "Your LinkedIn analytics data (from your profile's analytics dashboard)",
        "prompt": """You are a LinkedIn data analyst and growth strategist. I have pulled my LinkedIn analytics data and want to understand what the numbers are telling me and exactly what actions to take.

My analytics data (fill in what you can see from your LinkedIn dashboard):
- Profile views this week/month: [NUMBER]
- Search appearances this week/month: [NUMBER]
- Post impressions (last 30 days): [NUMBER]
- Follower count: [NUMBER]
- Follower growth (monthly): [NUMBER]
- Top 5 companies viewing my profile: [LIST]
- Top 5 job titles viewing my profile: [LIST]
- Geographic breakdown of viewers: [TOP LOCATIONS]
- My best performing post in the last month: [DESCRIBE]
- My worst performing post in the last month: [DESCRIBE]

My goal: [e.g. attract job offers / generate leads / build thought leadership]

Analyse my data and provide:

1. HEALTH ASSESSMENT: Are these numbers strong, average, or below benchmark for my industry and follower count? Provide context for each metric.
2. SIGNAL INTERPRETATION:
   - What are the companies/job titles viewing my profile telling me? Am I attracting the right audience?
   - What does my search appearance volume suggest about my keyword strategy?
   - What does the gap between my follower count and engagement rate suggest?
3. CONTENT PERFORMANCE DIAGNOSIS:
   Why did my best post perform well? Why did my worst post underperform? What should I do more of / less of?
4. PRIORITISED ACTION PLAN (next 30 days):
   Based on my data, the top 5 changes I should make to improve my metrics, in order of impact.
5. KPI DASHBOARD: Design a simple monthly tracking table with the 8 metrics I should monitor, my current baseline, and my 90-day target for each.""",
        "pro_tips": [
            "Who is viewing your profile is more valuable data than how many — if the wrong audience is finding you, your keywords need adjustment.",
            "A post that gets fewer views but more comments is performing better algorithmically than one with views but no engagement.",
            "Profile view spikes often correlate with specific posts — identify and replicate the content that drives them."
        ]
    },
    {
        "id": 37,
        "section": "11 Analytics & Continuous Optimisation",
        "title": "Quarterly LinkedIn Profile Review Protocol",
        "input": "Your career progress and goals from the past quarter",
        "prompt": """You are a LinkedIn profile optimisation coach who builds quarterly review systems for ambitious professionals. A LinkedIn profile should evolve with your career — this structured review ensures it never becomes outdated or misaligned with your current goals.

My quarterly review data:
- Significant achievements this quarter: [LIST ANY ACHIEVEMENTS, PROMOTIONS, PROJECTS, WINS]
- New skills acquired or courses completed: [LIST]
- New certifications or credentials: [LIST]
- Significant publications, talks, or media coverage: [LIST]
- Changes to my career goals: [ANY SHIFTS IN DIRECTION OR TARGET]
- Major new connections made: [LIST NOTABLE NEW CONNECTIONS]
- Content that performed well: [BEST PERFORMING POSTS OR ARTICLES]
- Profile metrics this quarter vs last quarter: [COMPARE IF POSSIBLE]
- Any opportunities I missed or wants I still have: [REFLECTIONS]

My overarching 12-month LinkedIn goal: [YOUR BIG GOAL]

Conduct a complete Quarterly LinkedIn Profile Review:

1. ACHIEVEMENT INTEGRATION: For each achievement I listed, tell me EXACTLY where and how to add it to my profile (which section, how to phrase it, what metric to add).
2. HEADLINE REFRESH CHECK: Does my current headline still reflect my positioning? Give me a quick assessment and update if needed.
3. ABOUT SECTION UPDATE TRIGGERS: Identify which sentences in my About section are now outdated and suggest specific replacements.
4. SKILLS SECTION REFRESH: Which new skills should I add? Which old ones should I deprioritise?
5. FEATURED SECTION REFRESH: Based on new content or achievements, what should I add, replace, or promote?
6. GOAL REALIGNMENT: Has my career direction shifted? If so, provide a profile pivot plan — the minimum changes needed to realign my profile with my new direction.
7. NEXT QUARTER PRIORITIES: The 3 most important profile improvements to focus on in Q[NEXT QUARTER] based on my trajectory.""",
        "pro_tips": [
            "Set a calendar reminder for the first week of each quarter for your LinkedIn profile review.",
            "Screenshot your profile at the beginning of each quarter — the visual comparison over time is motivating.",
            "Your LinkedIn profile is a living document, not a one-time task. The professionals who treat it that way out-compete those who don't."
        ]
    },
    {
        "id": 38,
        "section": "11 Analytics & Continuous Optimisation",
        "title": "LinkedIn Premium Features ROI Evaluator",
        "input": "Your current LinkedIn usage, career stage, and professional goals",
        "prompt": """You are a LinkedIn product expert and career ROI analyst. I want to make a data-driven decision about whether LinkedIn Premium is worth the investment for me, and if so, which tier and features I should actually use.

My context:
- Current LinkedIn tier: [Free / Premium Career / Premium Business / Sales Navigator / Recruiter]
- Primary reason I use LinkedIn: [e.g. job searching / recruiting / sales / thought leadership / networking]
- Career stage: [e.g. recent graduate / mid-career / senior leader / entrepreneur]
- Industry: [YOUR INDUSTRY]
- How often I use LinkedIn per week: [FREQUENCY]
- Current challenges or frustrations with LinkedIn: [WHAT IS NOT WORKING]
- Goals for the next 6 months: [YOUR SPECIFIC GOALS]
- Budget available: [e.g. happy to pay / limited budget / need to justify cost]

Provide a comprehensive LinkedIn Premium ROI Analysis:

1. FEATURE VALUE MAPPING:
   For MY specific situation, rate the value of each Premium feature (InMail credits / Who viewed your profile / LinkedIn Learning / Applicant insights / Advanced search / Open Profile / Job insights / Salary data) from HIGH / MEDIUM / LOW / NOT RELEVANT.
2. TIER COMPARISON:
   Based on my goals, compare Premium Career vs Premium Business vs Sales Navigator for my use case with a clear recommendation.
3. FREE ALTERNATIVE CHECKLIST:
   For each Premium feature, identify whether a free alternative exists and how to access it.
4. BREAK-EVEN ANALYSIS:
   If I am job searching: how many hours of search time or how many weeks off my job search timeline would justify the monthly cost?
   If I am selling/generating leads: how many leads or how much revenue would justify the monthly cost?
5. FREE TRIAL MAXIMISATION PLAN:
   If I were to start a free trial TODAY, give me a day-by-day plan to extract maximum value in the first 30 days.
6. MY RECOMMENDATION: A clear yes/no/which tier recommendation with reasoning.""",
        "pro_tips": [
            "LinkedIn Premium is most clearly worth it for active job seekers and B2B sales professionals.",
            "InMail credits have the highest ROI if you are using them for targeted, personalised outreach.",
            "LinkedIn Learning alone (included in Premium) can justify the cost if you are actively upskilling."
        ]
    },
    {
        "id": 39,
        "section": "11 Analytics & Continuous Optimisation",
        "title": "LinkedIn for Business Development & Lead Gen",
        "input": "Your service/product, ideal client profile, and sales goals",
        "prompt": """You are a LinkedIn B2B sales and business development strategist who has generated millions in pipeline through LinkedIn alone. I want to turn my LinkedIn profile into a lead generation engine for my business.

My business development context:
- What I sell (product or service): [DETAILED DESCRIPTION]
- Ideal client profile (ICP): [DESCRIBE YOUR PERFECT CLIENT — INDUSTRY, COMPANY SIZE, JOB TITLE, GEOGRAPHY, BUDGET]
- Average deal value: [APPROXIMATE VALUE]
- Current lead generation challenge: [e.g. not enough leads / low quality leads / long sales cycles / competition from commoditised alternatives]
- Monthly lead generation goal: [NUMBER OF LEADS OR CONVERSATIONS]
- Current LinkedIn activity: [DESCRIBE WHAT YOU DO TODAY]
- Sales process after LinkedIn connection: [HOW DO LEADS BECOME CLIENTS]

Build a complete LinkedIn Lead Generation System:

1. ICP TARGETING STRATEGY:
   How to use LinkedIn search, Sales Navigator (if applicable), and content to attract and identify my ideal clients — not just any leads.
2. PROFILE CONVERSION OPTIMISATION:
   Specific changes to my headline, About section, and Featured section to make my profile function as a landing page that converts curious visitors into enquiries.
3. CONTENT-LED LEAD GENERATION:
   The 5 types of posts that attract ICP engagement and generate inbound messages — with a framework for each.
4. OUTBOUND OUTREACH SYSTEM:
   A 7-touch LinkedIn outreach sequence specifically designed for my product/service and ICP — including connection request, value messages, case study share, soft ask, and follow-up.
5. CONVERSION TRIGGERS:
   Specific signals that indicate a LinkedIn connection is ready to be moved into a sales conversation, and the exact message to send when you see those signals.
6. SOCIAL SELLING INDEX TARGETS:
   The SSI scores I should aim for in each pillar to maximise my B2B lead generation effectiveness.
7. WEEKLY LEAD GEN ROUTINE:
   A precise 45-minute daily LinkedIn lead generation routine, broken down by activity and purpose.""",
        "pro_tips": [
            "Buyers research sellers on LinkedIn before any call — your profile is a sales asset, not just a CV.",
            "Posting content that your ICP finds valuable is the highest-leverage lead generation activity on LinkedIn.",
            "The fastest path from LinkedIn connection to sales conversation is always a piece of content that creates a 'that is my problem' moment for the reader."
        ]
    },
    {
        "id": 40,
        "section": "11 Analytics & Continuous Optimisation",
        "title": "LinkedIn Profile for Speaking & Media Opportunities",
        "input": "Your expertise, speaking experience, and media goals",
        "prompt": """You are a speaker bureau consultant and media relations specialist who works with thought leaders to build their speaking and media profiles. I want to use LinkedIn to attract conference speaking invitations, podcast appearances, media quotes, and advisory board opportunities.

My context:
- My area of expertise: [YOUR NICHE TOPIC — BE SPECIFIC]
- Existing speaking experience: [e.g. none / internal presentations / local events / TEDx / international keynotes]
- Existing media experience: [e.g. none / quoted in trade press / podcast guest / TV appearance]
- My signature topic(s): [THE 1-3 TALKS YOU COULD GIVE RIGHT NOW]
- Target speaking venues: [e.g. HR conferences / startup events / academic symposia / corporate training]
- Target media outlets: [e.g. BBC / Forbes / industry podcasts / national press]
- My unique angle or perspective: [WHAT MAKES YOUR POINT OF VIEW DISTINCTIVE]
- Social proof I have: [e.g. published book / research data / notable case studies / client names]

Design a LinkedIn Speaker & Media Profile Strategy:

1. SPEAKER POSITIONING IN HEADLINE:
   Write 5 headline variations that signal speaker/expert availability without looking desperate.
2. SPEAKING BIO IN ABOUT SECTION:
   Write a 300-word About section specifically optimised to attract event organisers and journalists — structured as a speaker bio would be, but in LinkedIn format.
3. FEATURED SECTION FOR SPEAKERS:
   The exact 5 items to feature (speaker reel, talk abstract, media mentions, published article, contact link) with a brief for creating any that don't exist yet.
4. CREATOR MODE & NEWSLETTER STRATEGY:
   Should I activate Creator Mode? What talk topic would make the best LinkedIn Newsletter? Provide a newsletter concept, name, and first 3 edition outlines.
5. SPEAKER LEAD GENERATION CONTENT:
   The 3 types of posts that conference organisers and podcast hosts specifically respond to, with examples tailored to my topic.
6. DIRECT OUTREACH TO EVENT ORGANISERS:
   A pitch message template to send to conference organisers and podcast hosts via LinkedIn DM (under 200 words) that generates responses.""",
        "pro_tips": [
            "A 2-3 minute speaker reel video in your Featured section is the single most powerful tool for booking speaking engagements.",
            "Activate Creator Mode to display your follower count prominently — social proof matters to organisers.",
            "Posting your talk insights as LinkedIn content BEFORE the event warms up the audience and signals your expertise to future organisers."
        ]
    }
]
