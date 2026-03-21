"""
Course Catalog Module
Comprehensive, domain-agnostic catalog of learning modules.
Works across Technical, Business, Operational, and Creative roles.
Each module maps to one or more skill areas with prerequisite chains.
"""

from typing import Dict, List, Any

COURSE_CATALOG: List[Dict[str, Any]] = [
    # ─────────────────────────────────────────────────────────
    # DOMAIN: PROGRAMMING & SOFTWARE ENGINEERING
    # ─────────────────────────────────────────────────────────
    {
        "id": "PROG-001",
        "title": "Programming Foundations",
        "skill_area": "programming",
        "domain": "Technical",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 10,
        "description": "Variables, control flow, functions, and data structures. Language-agnostic fundamentals applicable to Python, JavaScript, Java, or any modern language.",
        "prerequisites": [],
        "learning_outcomes": ["Write basic algorithms", "Understand loops and conditionals", "Work with arrays and dictionaries"],
        "keywords": ["programming", "coding", "software", "developer", "engineer", "python", "javascript", "java", "c++"],
    },
    {
        "id": "PROG-002",
        "title": "Object-Oriented Programming",
        "skill_area": "programming",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 8,
        "description": "Classes, inheritance, encapsulation, and polymorphism. Design patterns and SOLID principles.",
        "prerequisites": ["PROG-001"],
        "learning_outcomes": ["Design class hierarchies", "Apply design patterns", "Write maintainable OOP code"],
        "keywords": ["oop", "object oriented", "classes", "design patterns", "solid"],
    },
    {
        "id": "PROG-003",
        "title": "Data Structures & Algorithms",
        "skill_area": "algorithms",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 14,
        "description": "Trees, graphs, sorting, searching, dynamic programming, and complexity analysis.",
        "prerequisites": ["PROG-001"],
        "learning_outcomes": ["Analyze time/space complexity", "Implement graph traversals", "Solve optimization problems"],
        "keywords": ["algorithms", "data structures", "leetcode", "competitive programming", "cs fundamentals"],
    },
    {
        "id": "PROG-004",
        "title": "System Design Principles",
        "skill_area": "system_design",
        "domain": "Technical",
        "level": 3,
        "level_label": "Advanced",
        "duration_hours": 12,
        "description": "Scalable architectures, microservices, load balancing, caching, CAP theorem, and distributed systems.",
        "prerequisites": ["PROG-002", "PROG-003"],
        "learning_outcomes": ["Design systems for 10M+ users", "Identify bottlenecks", "Architect microservices"],
        "keywords": ["system design", "architecture", "scalability", "distributed systems", "microservices"],
    },
    {
        "id": "PROG-005",
        "title": "API Design & REST",
        "skill_area": "api_development",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 6,
        "description": "RESTful API design, HTTP methods, status codes, authentication, versioning, and OpenAPI/Swagger.",
        "prerequisites": ["PROG-001"],
        "learning_outcomes": ["Design RESTful endpoints", "Implement auth flows", "Document APIs with OpenAPI"],
        "keywords": ["api", "rest", "http", "backend", "endpoint", "swagger", "openapi"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: WEB DEVELOPMENT
    # ─────────────────────────────────────────────────────────
    {
        "id": "WEB-001",
        "title": "HTML & CSS Essentials",
        "skill_area": "web_development",
        "domain": "Technical",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 8,
        "description": "Semantic HTML5, CSS selectors, box model, flexbox, grid, and responsive design foundations.",
        "prerequisites": [],
        "learning_outcomes": ["Build responsive layouts", "Apply CSS animations", "Write accessible HTML"],
        "keywords": ["html", "css", "frontend", "web", "responsive design", "flexbox", "grid"],
    },
    {
        "id": "WEB-002",
        "title": "JavaScript & TypeScript",
        "skill_area": "web_development",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 12,
        "description": "ES6+, async/await, promises, TypeScript type system, and modern JavaScript patterns.",
        "prerequisites": ["PROG-001", "WEB-001"],
        "learning_outcomes": ["Write async JavaScript", "Type-safe TypeScript", "Handle events and DOM"],
        "keywords": ["javascript", "typescript", "js", "ts", "frontend", "react"],
    },
    {
        "id": "WEB-003",
        "title": "React & Modern Frontend",
        "skill_area": "frontend_frameworks",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 14,
        "description": "React hooks, state management (Redux/Zustand), component architecture, and performance optimization.",
        "prerequisites": ["WEB-002"],
        "learning_outcomes": ["Build SPA applications", "Manage complex state", "Optimize rendering"],
        "keywords": ["react", "nextjs", "vue", "angular", "frontend framework", "spa"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: DATA SCIENCE & ANALYTICS
    # ─────────────────────────────────────────────────────────
    {
        "id": "DATA-001",
        "title": "Data Literacy & Statistics",
        "skill_area": "data_literacy",
        "domain": "Technical",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "Descriptive statistics, distributions, hypothesis testing, correlation, and data interpretation.",
        "prerequisites": [],
        "learning_outcomes": ["Interpret statistical results", "Spot data quality issues", "Communicate findings"],
        "keywords": ["statistics", "data", "analytics", "data literacy", "excel", "business intelligence"],
    },
    {
        "id": "DATA-002",
        "title": "SQL & Database Querying",
        "skill_area": "sql",
        "domain": "Technical",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 8,
        "description": "SELECT, JOIN, GROUP BY, window functions, CTEs, query optimization, and database design basics.",
        "prerequisites": [],
        "learning_outcomes": ["Write complex SQL queries", "Optimize slow queries", "Design normalized schemas"],
        "keywords": ["sql", "database", "mysql", "postgresql", "data analysis", "queries"],
    },
    {
        "id": "DATA-003",
        "title": "Python for Data Analysis",
        "skill_area": "data_analysis",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 10,
        "description": "Pandas, NumPy, Matplotlib, data cleaning, transformation, and exploratory data analysis (EDA).",
        "prerequisites": ["PROG-001", "DATA-001"],
        "learning_outcomes": ["Clean messy datasets", "Perform EDA", "Create insightful visualizations"],
        "keywords": ["pandas", "numpy", "python", "data analysis", "eda", "data scientist"],
    },
    {
        "id": "DATA-004",
        "title": "Machine Learning Fundamentals",
        "skill_area": "machine_learning",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 16,
        "description": "Supervised/unsupervised learning, scikit-learn, model evaluation, cross-validation, and bias-variance tradeoff.",
        "prerequisites": ["DATA-003"],
        "learning_outcomes": ["Train and evaluate ML models", "Handle overfitting", "Select appropriate algorithms"],
        "keywords": ["machine learning", "ml", "scikit-learn", "classification", "regression", "ai"],
    },
    {
        "id": "DATA-005",
        "title": "Deep Learning & Neural Networks",
        "skill_area": "deep_learning",
        "domain": "Technical",
        "level": 3,
        "level_label": "Advanced",
        "duration_hours": 20,
        "description": "PyTorch/TensorFlow, CNNs, RNNs, transformers, training pipelines, and GPU optimization.",
        "prerequisites": ["DATA-004"],
        "learning_outcomes": ["Build neural networks", "Fine-tune transformers", "Deploy ML models"],
        "keywords": ["deep learning", "neural networks", "pytorch", "tensorflow", "nlp", "computer vision"],
    },
    {
        "id": "DATA-006",
        "title": "Business Intelligence & Dashboarding",
        "skill_area": "business_intelligence",
        "domain": "Technical",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "Tableau, Power BI, Looker — building dashboards, KPI tracking, and data storytelling.",
        "prerequisites": ["DATA-001"],
        "learning_outcomes": ["Build executive dashboards", "Create drill-down reports", "Tell stories with data"],
        "keywords": ["tableau", "power bi", "looker", "dashboard", "visualization", "reporting", "bi"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: CLOUD & DEVOPS
    # ─────────────────────────────────────────────────────────
    {
        "id": "CLOUD-001",
        "title": "Cloud Computing Fundamentals",
        "skill_area": "cloud_computing",
        "domain": "Technical",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 8,
        "description": "IaaS, PaaS, SaaS models; AWS/GCP/Azure core services; pricing, IAM, and shared responsibility.",
        "prerequisites": [],
        "learning_outcomes": ["Navigate cloud consoles", "Understand cloud billing", "Configure IAM policies"],
        "keywords": ["cloud", "aws", "azure", "gcp", "cloud computing", "devops", "sre"],
    },
    {
        "id": "CLOUD-002",
        "title": "Docker & Containerization",
        "skill_area": "containerization",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 8,
        "description": "Docker images, containers, docker-compose, container registries, and multi-stage builds.",
        "prerequisites": ["CLOUD-001"],
        "learning_outcomes": ["Containerize applications", "Write docker-compose configs", "Push to registries"],
        "keywords": ["docker", "containers", "devops", "deployment", "containerization"],
    },
    {
        "id": "CLOUD-003",
        "title": "Kubernetes & Orchestration",
        "skill_area": "kubernetes",
        "domain": "Technical",
        "level": 3,
        "level_label": "Advanced",
        "duration_hours": 14,
        "description": "Pods, deployments, services, ingress, Helm charts, autoscaling, and cluster management.",
        "prerequisites": ["CLOUD-002"],
        "learning_outcomes": ["Deploy to Kubernetes", "Configure autoscaling", "Manage Helm releases"],
        "keywords": ["kubernetes", "k8s", "orchestration", "helm", "devops", "infrastructure"],
    },
    {
        "id": "CLOUD-004",
        "title": "CI/CD & DevOps Practices",
        "skill_area": "cicd",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 10,
        "description": "GitHub Actions, Jenkins, GitLab CI — pipelines, automated testing, deployment strategies, and monitoring.",
        "prerequisites": ["CLOUD-001"],
        "learning_outcomes": ["Build CI/CD pipelines", "Implement blue-green deployments", "Set up alerts"],
        "keywords": ["cicd", "github actions", "jenkins", "devops", "automation", "deployment pipeline"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: CYBERSECURITY
    # ─────────────────────────────────────────────────────────
    {
        "id": "SEC-001",
        "title": "Cybersecurity Fundamentals",
        "skill_area": "cybersecurity",
        "domain": "Technical",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 8,
        "description": "CIA triad, threat modeling, common vulnerabilities (OWASP Top 10), encryption basics, and security hygiene.",
        "prerequisites": [],
        "learning_outcomes": ["Identify common threats", "Apply basic encryption", "Conduct threat modeling"],
        "keywords": ["security", "cybersecurity", "infosec", "owasp", "penetration testing", "soc"],
    },
    {
        "id": "SEC-002",
        "title": "Network Security",
        "skill_area": "network_security",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 10,
        "description": "Firewalls, VPNs, intrusion detection, zero-trust architecture, and network protocol security.",
        "prerequisites": ["SEC-001"],
        "learning_outcomes": ["Configure firewalls", "Design zero-trust networks", "Analyze network traffic"],
        "keywords": ["network security", "firewall", "vpn", "zero trust", "ids", "ips"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: PRODUCT MANAGEMENT
    # ─────────────────────────────────────────────────────────
    {
        "id": "PM-001",
        "title": "Product Management Foundations",
        "skill_area": "product_management",
        "domain": "Business",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 8,
        "description": "Product lifecycle, user research, PRD writing, prioritization frameworks (RICE, MoSCoW), and stakeholder management.",
        "prerequisites": [],
        "learning_outcomes": ["Write clear PRDs", "Prioritize feature backlogs", "Run discovery interviews"],
        "keywords": ["product management", "pm", "product manager", "product owner", "backlog", "roadmap"],
    },
    {
        "id": "PM-002",
        "title": "Agile & Scrum",
        "skill_area": "agile",
        "domain": "Business",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "Scrum ceremonies, sprint planning, kanban, retrospectives, story points, and velocity tracking.",
        "prerequisites": [],
        "learning_outcomes": ["Run sprint ceremonies", "Manage kanban boards", "Estimate story points"],
        "keywords": ["agile", "scrum", "sprint", "kanban", "jira", "project management", "product owner"],
    },
    {
        "id": "PM-003",
        "title": "Product Analytics & Metrics",
        "skill_area": "product_analytics",
        "domain": "Business",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 8,
        "description": "North Star metrics, funnels, cohort analysis, A/B testing, and product instrumentation with Mixpanel/Amplitude.",
        "prerequisites": ["PM-001", "DATA-001"],
        "learning_outcomes": ["Define North Star metrics", "Design A/B tests", "Analyze user funnels"],
        "keywords": ["product analytics", "metrics", "kpi", "ab testing", "mixpanel", "amplitude", "growth"],
    },
    {
        "id": "PM-004",
        "title": "Go-to-Market Strategy",
        "skill_area": "gtm_strategy",
        "domain": "Business",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 6,
        "description": "Launch planning, competitive positioning, pricing strategy, customer segmentation, and GTM execution.",
        "prerequisites": ["PM-001"],
        "learning_outcomes": ["Create launch plans", "Define pricing tiers", "Segment target customers"],
        "keywords": ["go to market", "gtm", "launch", "pricing", "positioning", "product marketing"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: MARKETING
    # ─────────────────────────────────────────────────────────
    {
        "id": "MKT-001",
        "title": "Digital Marketing Fundamentals",
        "skill_area": "digital_marketing",
        "domain": "Business",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 8,
        "description": "SEO, SEM, social media marketing, email marketing, content strategy, and marketing funnel basics.",
        "prerequisites": [],
        "learning_outcomes": ["Run search campaigns", "Write SEO content", "Build email sequences"],
        "keywords": ["marketing", "digital marketing", "seo", "sem", "social media", "content marketing"],
    },
    {
        "id": "MKT-002",
        "title": "Growth Hacking & Acquisition",
        "skill_area": "growth_marketing",
        "domain": "Business",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 8,
        "description": "Viral loops, referral programs, paid acquisition (Meta Ads, Google Ads), CAC/LTV optimization.",
        "prerequisites": ["MKT-001"],
        "learning_outcomes": ["Optimize CAC", "Build referral programs", "Run paid campaigns"],
        "keywords": ["growth", "acquisition", "paid ads", "meta ads", "google ads", "growth hacking"],
    },
    {
        "id": "MKT-003",
        "title": "Brand Strategy & Positioning",
        "skill_area": "brand_strategy",
        "domain": "Business",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 6,
        "description": "Brand architecture, voice and tone, competitive differentiation, brand equity measurement.",
        "prerequisites": ["MKT-001"],
        "learning_outcomes": ["Define brand positioning", "Create brand guidelines", "Measure brand equity"],
        "keywords": ["brand", "branding", "brand strategy", "positioning", "marketing"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: SALES
    # ─────────────────────────────────────────────────────────
    {
        "id": "SALES-001",
        "title": "Sales Fundamentals",
        "skill_area": "sales",
        "domain": "Business",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "Sales process (BANT, MEDDIC), prospecting, discovery calls, objection handling, and CRM basics.",
        "prerequisites": [],
        "learning_outcomes": ["Qualify leads with BANT", "Handle common objections", "Use CRM effectively"],
        "keywords": ["sales", "account executive", "sdr", "bdr", "crm", "salesforce", "hubspot"],
    },
    {
        "id": "SALES-002",
        "title": "Enterprise B2B Sales",
        "skill_area": "enterprise_sales",
        "domain": "Business",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 10,
        "description": "Complex deal cycles, multi-stakeholder selling, RFP responses, contract negotiation, and executive selling.",
        "prerequisites": ["SALES-001"],
        "learning_outcomes": ["Navigate complex deals", "Present to C-suite", "Negotiate contracts"],
        "keywords": ["enterprise sales", "b2b", "account management", "negotiation", "rfp"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: FINANCE & ACCOUNTING
    # ─────────────────────────────────────────────────────────
    {
        "id": "FIN-001",
        "title": "Financial Literacy Foundations",
        "skill_area": "financial_literacy",
        "domain": "Business",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "P&L, balance sheet, cash flow statements, budgeting basics, and financial ratio interpretation.",
        "prerequisites": [],
        "learning_outcomes": ["Read financial statements", "Build basic budgets", "Calculate key ratios"],
        "keywords": ["finance", "accounting", "financial statements", "p&l", "budgeting", "cfo"],
    },
    {
        "id": "FIN-002",
        "title": "Financial Modeling & Valuation",
        "skill_area": "financial_modeling",
        "domain": "Business",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 12,
        "description": "DCF analysis, comparable company analysis, LBO modeling, sensitivity analysis in Excel/Google Sheets.",
        "prerequisites": ["FIN-001"],
        "learning_outcomes": ["Build 3-statement models", "Value companies with DCF", "Run scenario analysis"],
        "keywords": ["financial modeling", "valuation", "dcf", "lbo", "excel", "investment banking", "finance"],
    },
    {
        "id": "FIN-003",
        "title": "Corporate Finance & Strategy",
        "skill_area": "corporate_finance",
        "domain": "Business",
        "level": 3,
        "level_label": "Advanced",
        "duration_hours": 10,
        "description": "Capital structure, M&A strategy, WACC, capital allocation, and strategic financial planning.",
        "prerequisites": ["FIN-002"],
        "learning_outcomes": ["Optimize capital structure", "Evaluate M&A targets", "Present to board"],
        "keywords": ["corporate finance", "m&a", "capital structure", "wacc", "strategy", "cfo", "vp finance"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: HUMAN RESOURCES
    # ─────────────────────────────────────────────────────────
    {
        "id": "HR-001",
        "title": "HR Fundamentals",
        "skill_area": "human_resources",
        "domain": "Business",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "Employee lifecycle, recruitment basics, onboarding design, performance management, and labor law essentials.",
        "prerequisites": [],
        "learning_outcomes": ["Design onboarding programs", "Conduct structured interviews", "Manage performance cycles"],
        "keywords": ["hr", "human resources", "recruiting", "talent", "people ops", "hrbp"],
    },
    {
        "id": "HR-002",
        "title": "Talent Acquisition & Recruiting",
        "skill_area": "recruiting",
        "domain": "Business",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 8,
        "description": "Sourcing strategies, structured interviews, employer branding, ATS, and DEI recruiting practices.",
        "prerequisites": ["HR-001"],
        "learning_outcomes": ["Source passive candidates", "Run structured panels", "Reduce bias in hiring"],
        "keywords": ["recruiting", "talent acquisition", "sourcing", "hiring", "ats", "employer branding"],
    },
    {
        "id": "HR-003",
        "title": "People Analytics & HRIS",
        "skill_area": "people_analytics",
        "domain": "Business",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 6,
        "description": "Workforce planning, attrition modeling, engagement surveys, HRIS systems (Workday, BambooHR).",
        "prerequisites": ["HR-001", "DATA-001"],
        "learning_outcomes": ["Build attrition models", "Design engagement surveys", "Report on workforce KPIs"],
        "keywords": ["people analytics", "hris", "workday", "bamboohr", "hr analytics", "workforce planning"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: OPERATIONS & SUPPLY CHAIN
    # ─────────────────────────────────────────────────────────
    {
        "id": "OPS-001",
        "title": "Operations Management",
        "skill_area": "operations",
        "domain": "Operational",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "Process mapping, bottleneck analysis, KPI setting, SOPs, and capacity planning fundamentals.",
        "prerequisites": [],
        "learning_outcomes": ["Map business processes", "Identify bottlenecks", "Write SOPs"],
        "keywords": ["operations", "process improvement", "ops", "sop", "capacity planning", "efficiency"],
    },
    {
        "id": "OPS-002",
        "title": "Lean & Six Sigma",
        "skill_area": "lean_six_sigma",
        "domain": "Operational",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 10,
        "description": "Lean principles (5S, Kaizen, value stream mapping), Six Sigma DMAIC methodology, and waste elimination.",
        "prerequisites": ["OPS-001"],
        "learning_outcomes": ["Conduct Kaizen events", "Apply DMAIC", "Reduce process waste by 20%+"],
        "keywords": ["lean", "six sigma", "kaizen", "dmaic", "continuous improvement", "process improvement"],
    },
    {
        "id": "OPS-003",
        "title": "Supply Chain Management",
        "skill_area": "supply_chain",
        "domain": "Operational",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 10,
        "description": "Procurement, inventory management, logistics, demand forecasting, and supplier relationship management.",
        "prerequisites": ["OPS-001"],
        "learning_outcomes": ["Optimize inventory levels", "Manage supplier relationships", "Forecast demand"],
        "keywords": ["supply chain", "procurement", "logistics", "inventory", "scm", "vendor management"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: DESIGN & UX
    # ─────────────────────────────────────────────────────────
    {
        "id": "UX-001",
        "title": "UX Design Fundamentals",
        "skill_area": "ux_design",
        "domain": "Creative",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 8,
        "description": "User research, personas, journey mapping, wireframing, usability heuristics, and information architecture.",
        "prerequisites": [],
        "learning_outcomes": ["Create user personas", "Map user journeys", "Conduct usability tests"],
        "keywords": ["ux", "user experience", "design", "wireframing", "usability", "ui ux", "product design"],
    },
    {
        "id": "UX-002",
        "title": "UI Design & Visual Systems",
        "skill_area": "ui_design",
        "domain": "Creative",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 10,
        "description": "Figma mastery, design systems, typography, color theory, accessibility (WCAG), and interaction design.",
        "prerequisites": ["UX-001"],
        "learning_outcomes": ["Build design systems", "Create accessible interfaces", "Prototype in Figma"],
        "keywords": ["ui design", "figma", "design system", "visual design", "interaction design", "accessibility"],
    },
    {
        "id": "UX-003",
        "title": "User Research Methods",
        "skill_area": "user_research",
        "domain": "Creative",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 8,
        "description": "Qualitative and quantitative research, survey design, A/B testing, tree testing, and synthesis methods.",
        "prerequisites": ["UX-001"],
        "learning_outcomes": ["Design research studies", "Synthesize qualitative data", "Present research findings"],
        "keywords": ["user research", "qualitative research", "usability testing", "surveys", "ux research"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: LEADERSHIP & SOFT SKILLS
    # ─────────────────────────────────────────────────────────
    {
        "id": "LEAD-001",
        "title": "Communication & Presentation",
        "skill_area": "communication",
        "domain": "Soft Skills",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 4,
        "description": "Clear written communication, executive presentations, active listening, and persuasive storytelling.",
        "prerequisites": [],
        "learning_outcomes": ["Write executive memos", "Present to senior leadership", "Structure persuasive arguments"],
        "keywords": ["communication", "presentation", "writing", "public speaking", "storytelling", "soft skills"],
    },
    {
        "id": "LEAD-002",
        "title": "Leadership & Team Management",
        "skill_area": "leadership",
        "domain": "Soft Skills",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 8,
        "description": "Situational leadership, coaching frameworks, giving feedback, conflict resolution, and team motivation.",
        "prerequisites": ["LEAD-001"],
        "learning_outcomes": ["Coach direct reports", "Resolve team conflicts", "Run 1:1s effectively"],
        "keywords": ["leadership", "management", "team lead", "people management", "coaching", "manager"],
    },
    {
        "id": "LEAD-003",
        "title": "Strategic Thinking & Decision-Making",
        "skill_area": "strategic_thinking",
        "domain": "Soft Skills",
        "level": 3,
        "level_label": "Advanced",
        "duration_hours": 6,
        "description": "First-principles thinking, SWOT, Porter's Five Forces, decision matrices, and OKR setting.",
        "prerequisites": ["LEAD-002"],
        "learning_outcomes": ["Build strategic plans", "Define company OKRs", "Make data-driven decisions"],
        "keywords": ["strategy", "strategic thinking", "okr", "decision making", "leadership", "executive", "vp", "director"],
    },
    {
        "id": "LEAD-004",
        "title": "Project Management",
        "skill_area": "project_management",
        "domain": "Soft Skills",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "PMBOK basics, Gantt charts, risk registers, stakeholder maps, milestone tracking, and scope management.",
        "prerequisites": [],
        "learning_outcomes": ["Build project plans", "Manage stakeholders", "Track milestones and risks"],
        "keywords": ["project management", "pmp", "gantt", "stakeholder", "risk management", "program manager"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: AI & GENERATIVE AI
    # ─────────────────────────────────────────────────────────
    {
        "id": "AI-001",
        "title": "AI/ML Literacy for Business",
        "skill_area": "ai_literacy",
        "domain": "Technical",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 4,
        "description": "What AI/ML can and cannot do, use cases by industry, responsible AI, and how to work with AI teams.",
        "prerequisites": [],
        "learning_outcomes": ["Identify AI opportunities", "Evaluate AI vendor claims", "Champion responsible AI"],
        "keywords": ["ai", "machine learning", "generative ai", "llm", "ai literacy", "chatgpt"],
    },
    {
        "id": "AI-002",
        "title": "Prompt Engineering & LLM Applications",
        "skill_area": "prompt_engineering",
        "domain": "Technical",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 6,
        "description": "Chain-of-thought prompting, RAG architectures, tool use, evaluation, and building LLM-powered apps.",
        "prerequisites": ["AI-001"],
        "learning_outcomes": ["Write effective prompts", "Build RAG pipelines", "Evaluate LLM outputs"],
        "keywords": ["prompt engineering", "llm", "rag", "generative ai", "openai", "langchain", "claude"],
    },
    {
        "id": "AI-003",
        "title": "MLOps & Model Deployment",
        "skill_area": "mlops",
        "domain": "Technical",
        "level": 3,
        "level_label": "Advanced",
        "duration_hours": 12,
        "description": "Model serving, monitoring, drift detection, feature stores, ML pipelines, and experiment tracking (MLflow).",
        "prerequisites": ["DATA-005", "CLOUD-002"],
        "learning_outcomes": ["Deploy models to production", "Monitor for drift", "Build ML pipelines"],
        "keywords": ["mlops", "ml deployment", "model serving", "mlflow", "feature store", "model monitoring"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: LEGAL & COMPLIANCE
    # ─────────────────────────────────────────────────────────
    {
        "id": "LEGAL-001",
        "title": "Business Law & Compliance Basics",
        "skill_area": "legal_compliance",
        "domain": "Business",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "Contract basics, IP fundamentals, employment law, GDPR/privacy, and regulatory compliance frameworks.",
        "prerequisites": [],
        "learning_outcomes": ["Review basic contracts", "Identify compliance risks", "Navigate GDPR requirements"],
        "keywords": ["legal", "compliance", "contracts", "gdpr", "privacy", "regulatory", "legal counsel"],
    },
    # ─────────────────────────────────────────────────────────
    # DOMAIN: CUSTOMER SUCCESS
    # ─────────────────────────────────────────────────────────
    {
        "id": "CS-001",
        "title": "Customer Success Fundamentals",
        "skill_area": "customer_success",
        "domain": "Business",
        "level": 1,
        "level_label": "Beginner",
        "duration_hours": 6,
        "description": "Onboarding customers, QBRs, health scoring, churn prevention, and NPS/CSAT measurement.",
        "prerequisites": [],
        "learning_outcomes": ["Run customer QBRs", "Build health score models", "Reduce churn by 15%+"],
        "keywords": ["customer success", "cs", "csm", "churn", "nps", "csat", "customer experience"],
    },
    {
        "id": "CS-002",
        "title": "Account Management & Expansion",
        "skill_area": "account_management",
        "domain": "Business",
        "level": 2,
        "level_label": "Intermediate",
        "duration_hours": 8,
        "description": "Upsell/cross-sell strategies, stakeholder mapping, executive relationship building, and renewal playbooks.",
        "prerequisites": ["CS-001"],
        "learning_outcomes": ["Drive 120%+ NRR", "Map account stakeholders", "Execute renewal playbooks"],
        "keywords": ["account management", "upsell", "expansion revenue", "renewal", "nrr", "customer success"],
    },
]


def get_all_modules() -> List[Dict[str, Any]]:
    """Return the full course catalog."""
    return COURSE_CATALOG


def get_module_by_id(module_id: str) -> Dict[str, Any]:
    """Fetch a specific module by its ID."""
    for module in COURSE_CATALOG:
        if module["id"] == module_id:
            return module
    return {}


def get_modules_by_domain(domain: str) -> List[Dict[str, Any]]:
    """Filter modules by domain."""
    return [m for m in COURSE_CATALOG if m["domain"].lower() == domain.lower()]


def get_modules_by_skill(skill_area: str) -> List[Dict[str, Any]]:
    """Find modules matching a skill area."""
    return [m for m in COURSE_CATALOG if skill_area.lower() in m["skill_area"].lower()]


def search_modules(query: str) -> List[Dict[str, Any]]:
    """
    Fuzzy keyword search across title, skill_area, description, and keywords.
    Returns ranked list of matching modules.
    """
    query_lower = query.lower()
    results = []
    for module in COURSE_CATALOG:
        score = 0
        if query_lower in module["title"].lower():
            score += 10
        if query_lower in module["skill_area"].lower():
            score += 8
        if any(query_lower in kw.lower() for kw in module.get("keywords", [])):
            score += 6
        if query_lower in module["description"].lower():
            score += 3
        if score > 0:
            results.append((score, module))
    results.sort(key=lambda x: x[0], reverse=True)
    return [m for _, m in results]


def get_catalog_summary() -> Dict[str, Any]:
    """Return metadata about the catalog for transparency."""
    domains = {}
    for m in COURSE_CATALOG:
        domains.setdefault(m["domain"], 0)
        domains[m["domain"]] += 1
    return {
        "total_modules": len(COURSE_CATALOG),
        "domains": domains,
        "total_hours": sum(m["duration_hours"] for m in COURSE_CATALOG),
        "levels": {
            "Beginner": sum(1 for m in COURSE_CATALOG if m["level"] == 1),
            "Intermediate": sum(1 for m in COURSE_CATALOG if m["level"] == 2),
            "Advanced": sum(1 for m in COURSE_CATALOG if m["level"] == 3),
        },
    }
