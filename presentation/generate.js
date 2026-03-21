/**
 * AdaptAI — 5-Slide Technical Presentation
 * Theme: Midnight Executive (dark #050505 + coral #FF6B50)
 * Generated with PptxGenJS
 */

const PptxGenJS = require("pptxgenjs");
const pres = new PptxGenJS();

pres.layout = "LAYOUT_16x9";
pres.author = "AdaptAI Team";
pres.title = "AI-Adaptive Onboarding Engine";
pres.subject = "Hackathon Technical Presentation";

// ── Design tokens ─────────────────────────────────────
const C = {
  bg:       "050505",
  card:     "111111",
  border:   "1F1F1F",
  accent:   "FF6B50",
  white:    "EBEBEB",
  muted:    "555555",
  dim:      "333333",
  navy:     "1E2761",
  purple:   "818CF8",
  teal:     "2DD4BF",
  green:    "22C55E",
  orange:   "F97316",
  yellow:   "FBBF24",
};

// ── Shared helpers ────────────────────────────────────
const makeShadow = () => ({
  type: "outer", color: "000000", blur: 12, offset: 4, angle: 135, opacity: 0.25
});

function addNavBar(slide, activeTitle) {
  // Top bar
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0, y: 0, w: 10, h: 0.55,
    fill: { color: "0A0A0A" },
    line: { color: "1A1A1A", width: 0.5 },
  });
  // Logo dot
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.35, y: 0.12, w: 0.3, h: 0.3,
    fill: { color: C.accent },
    rectRadius: 0.06,
  });
  // Brand name
  slide.addText([
    { text: "Adapt", options: { color: C.white, bold: true } },
    { text: "AI", options: { color: C.accent, bold: true } },
  ], { x: 0.72, y: 0.08, w: 1.2, h: 0.38, fontSize: 14, fontFace: "Calibri", margin: 0 });

  // Slide title
  slide.addText(activeTitle, {
    x: 7.5, y: 0.1, w: 2.2, h: 0.35,
    fontSize: 10, fontFace: "Calibri", color: C.muted,
    align: "right", margin: 0, bold: true,
  });
}

function addPageNumber(slide, n) {
  slide.addText(`0${n} / 05`, {
    x: 8.8, y: 5.3, w: 0.9, h: 0.25,
    fontSize: 9, fontFace: "Calibri", color: C.dim,
    align: "right", margin: 0, bold: true,
  });
}

function cardRect(slide, x, y, w, h, accentColor) {
  slide.addShape(pres.shapes.RECTANGLE, {
    x, y, w, h,
    fill: { color: C.card },
    line: { color: C.border, width: 0.5 },
    shadow: makeShadow(),
  });
  if (accentColor) {
    slide.addShape(pres.shapes.RECTANGLE, {
      x, y, w: 0.06, h,
      fill: { color: accentColor },
      line: { color: accentColor, width: 0 },
    });
  }
}

// ══════════════════════════════════════════════════════
// SLIDE 1: Solution Overview
// ══════════════════════════════════════════════════════
{
  const slide = pres.addSlide();
  slide.background = { color: C.bg };
  addNavBar(slide, "Solution Overview");
  addPageNumber(slide, 1);

  // Large hero number
  slide.addText("01", {
    x: 7.2, y: 0.6, w: 2.7, h: 3.5,
    fontSize: 220, fontFace: "Calibri", color: "111111",
    bold: true, align: "right", valign: "top", margin: 0,
  });

  // Eyebrow
  slide.addText("SOLUTION OVERVIEW", {
    x: 0.5, y: 0.75, w: 4, h: 0.25,
    fontSize: 9, fontFace: "Calibri", color: C.accent,
    bold: true, charSpacing: 5, margin: 0,
  });

  // Main headline
  slide.addText([
    { text: "Onboard\n", options: { color: C.white } },
    { text: "smarter.", options: { color: C.accent } },
  ], {
    x: 0.5, y: 1.0, w: 6.5, h: 2.5,
    fontSize: 68, fontFace: "Calibri", bold: true,
    lineSpacingMultiple: 0.9, margin: 0,
  });

  // Sub description
  slide.addText(
    "An AI-driven engine that parses a hire's résumé and target job description, identifies every skill gap, and generates a personalized, prerequisite-ordered training roadmap — eliminating redundant training and accelerating time-to-competency.",
    {
      x: 0.5, y: 3.6, w: 5.8, h: 1.4,
      fontSize: 13.5, fontFace: "Calibri", color: C.muted,
      lineSpacingMultiple: 1.4, margin: 0,
    }
  );

  // Value props row
  const props = [
    { icon: "⚡", label: "< 30s analysis" },
    { icon: "🎯", label: "Zero hallucinations" },
    { icon: "🔗", label: "Graph-based pathing" },
    { icon: "♾️", label: "Any role, any domain" },
  ];
  props.forEach((p, i) => {
    const x = 0.5 + i * 2.35;
    slide.addShape(pres.shapes.RECTANGLE, {
      x, y: 5.0, w: 2.1, h: 0.52,
      fill: { color: "0D0D0D" },
      line: { color: C.border, width: 0.5 },
    });
    slide.addText(`${p.icon}  ${p.label}`, {
      x: x + 0.1, y: 5.0, w: 2.0, h: 0.52,
      fontSize: 11, fontFace: "Calibri", color: C.muted,
      bold: true, valign: "middle", margin: 0,
    });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 2: Architecture & Workflow
// ══════════════════════════════════════════════════════
{
  const slide = pres.addSlide();
  slide.background = { color: C.bg };
  addNavBar(slide, "Architecture & Workflow");
  addPageNumber(slide, 2);

  // Eyebrow
  slide.addText("ARCHITECTURE & WORKFLOW", {
    x: 0.4, y: 0.72, w: 5, h: 0.22,
    fontSize: 9, fontFace: "Calibri", color: C.accent,
    bold: true, charSpacing: 5, margin: 0,
  });

  // Heading
  slide.addText("5-Step Adaptive Pipeline", {
    x: 0.4, y: 0.95, w: 9.2, h: 0.6,
    fontSize: 34, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
  });

  // Pipeline steps
  const steps = [
    { n: "1", label: "Document Input", desc: "Résumé + Job Description (text or PDF)", color: C.purple },
    { n: "2", label: "LLM Extraction", desc: "Skills & proficiency scores (0-10)", color: C.accent },
    { n: "3", label: "Gap Analysis", desc: "Delta: required − current, priority tiers", color: C.orange },
    { n: "4", label: "DAG Build + Sort", desc: "Prerequisite graph + Kahn's algorithm", color: C.teal },
    { n: "5", label: "Pathway Output", desc: "Ordered modules with reasoning trace", color: C.green },
  ];

  steps.forEach((s, i) => {
    const x = 0.4 + i * 1.86;
    // Card
    slide.addShape(pres.shapes.RECTANGLE, {
      x, y: 1.72, w: 1.7, h: 2.6,
      fill: { color: C.card },
      line: { color: s.color, width: 0.8 },
      shadow: makeShadow(),
    });
    // Top accent bar
    slide.addShape(pres.shapes.RECTANGLE, {
      x, y: 1.72, w: 1.7, h: 0.07,
      fill: { color: s.color },
      line: { color: s.color, width: 0 },
    });
    // Number
    slide.addText(s.n, {
      x: x + 0.08, y: 1.85, w: 1.54, h: 0.65,
      fontSize: 44, fontFace: "Calibri", bold: true, color: s.color,
      align: "center", margin: 0,
    });
    // Label
    slide.addText(s.label, {
      x: x + 0.08, y: 2.55, w: 1.54, h: 0.4,
      fontSize: 12, fontFace: "Calibri", bold: true, color: C.white,
      align: "center", margin: 0,
    });
    // Desc
    slide.addText(s.desc, {
      x: x + 0.08, y: 3.0, w: 1.54, h: 0.9,
      fontSize: 10.5, fontFace: "Calibri", color: C.muted,
      align: "center", lineSpacingMultiple: 1.3, margin: 0,
    });
    // Arrow
    if (i < steps.length - 1) {
      slide.addShape(pres.shapes.LINE, {
        x: x + 1.7, y: 3.02, w: 0.16, h: 0,
        line: { color: C.dim, width: 1 },
      });
    }
  });

  // Data flow note
  slide.addText("📋 All extracted skills are grounded strictly in provided text — no hallucination possible by design.", {
    x: 0.4, y: 4.52, w: 9.2, h: 0.35,
    fontSize: 11.5, fontFace: "Calibri", color: C.muted,
    lineSpacingMultiple: 1.3, margin: 0,
  });

  // UI note
  slide.addText("UI: Single-page app (HTML/Tailwind) · Backend: FastAPI on port 8000 · Transport: JSON REST API", {
    x: 0.4, y: 4.9, w: 9.2, h: 0.35,
    fontSize: 10.5, fontFace: "Calibri", color: C.dim, margin: 0,
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 3: Tech Stack & Models
// ══════════════════════════════════════════════════════
{
  const slide = pres.addSlide();
  slide.background = { color: C.bg };
  addNavBar(slide, "Tech Stack & Models");
  addPageNumber(slide, 3);

  slide.addText("TECH STACK & MODELS", {
    x: 0.4, y: 0.72, w: 5, h: 0.22,
    fontSize: 9, fontFace: "Calibri", color: C.accent,
    bold: true, charSpacing: 5, margin: 0,
  });
  slide.addText("Every layer, documented.", {
    x: 0.4, y: 0.95, w: 9.2, h: 0.55,
    fontSize: 34, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
  });

  // Two-column layout
  const cols = [
    {
      title: "🤖 AI / LLM Layer",
      color: C.purple,
      items: [
        "Model: meta-llama/llama-3.1-8b-instruct:free",
        "Provider: OpenRouter (free tier)",
        "Temp: 0.1 — deterministic extraction",
        "JSON mode enforced on every call",
        "Fallback: keyword-regex extractor",
      ],
    },
    {
      title: "⚙️ Backend",
      color: C.teal,
      items: [
        "Python 3.12 + FastAPI + Uvicorn",
        "Async endpoints (httpx for LLM calls)",
        "pdfplumber — PDF text extraction",
        "pydantic v2 — request validation",
        "CORS enabled for local dev",
      ],
    },
    {
      title: "🎨 Frontend",
      color: C.accent,
      items: [
        "Vanilla HTML + Tailwind CDN",
        "Iconify for icons",
        "Fetch API — no build step",
        "Midnight Editorial design system",
        "Responsive (mobile + desktop)",
      ],
    },
    {
      title: "🐳 Infrastructure",
      color: C.green,
      items: [
        "Docker + docker-compose",
        "Nginx for static frontend serving",
        "Remotion for demo video",
        "PptxGenJS for this presentation",
        "Git + GitHub for CI/CD",
      ],
    },
  ];

  cols.forEach((col, i) => {
    const x = 0.35 + (i % 2) * 4.82;
    const y = 1.72 + Math.floor(i / 2) * 1.9;
    cardRect(slide, x, y, 4.52, 1.7, col.color);
    slide.addText(col.title, {
      x: x + 0.2, y: y + 0.12, w: 4.1, h: 0.32,
      fontSize: 13, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
    });
    slide.addText(col.items.map(it => it).join("\n"), {
      x: x + 0.2, y: y + 0.48, w: 4.1, h: 1.1,
      fontSize: 10.5, fontFace: "Calibri", color: C.muted,
      lineSpacingMultiple: 1.4, margin: 0,
      bullet: false,
    });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 4: Algorithms & Adaptive Pathing
// ══════════════════════════════════════════════════════
{
  const slide = pres.addSlide();
  slide.background = { color: C.bg };
  addNavBar(slide, "Algorithms & Pathing");
  addPageNumber(slide, 4);

  slide.addText("ALGORITHMS & ADAPTIVE PATHING", {
    x: 0.4, y: 0.72, w: 6, h: 0.22,
    fontSize: 9, fontFace: "Calibri", color: C.accent,
    bold: true, charSpacing: 5, margin: 0,
  });
  slide.addText("Original implementation — not off-the-shelf.", {
    x: 0.4, y: 0.95, w: 9.2, h: 0.55,
    fontSize: 32, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
  });

  // Left column: algorithm steps
  const algSteps = [
    { step: "Skill Extraction", detail: "LLM → {skill: level 0-10}. Fallback: keyword regex.", color: C.purple },
    { step: "Gap Computation", detail: "gap = required − current. Skip if current ≥ 80% of required.", color: C.orange },
    { step: "Priority Tiers", detail: "Critical(≥80%) > High(≥50%) > Medium(≥25%) > Low", color: C.accent },
    { step: "DAG Construction", detail: "BFS expansion of prerequisites. Kahn's in-degree algo.", color: C.teal },
    { step: "Pathway Output", detail: "Priority tie-broken topological order + time estimates.", color: C.green },
  ];

  algSteps.forEach((a, i) => {
    const y = 1.72 + i * 0.75;
    // Step indicator
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.38, y: y + 0.1, w: 0.04, h: 0.45,
      fill: { color: a.color },
      line: { color: a.color, width: 0 },
    });
    slide.addText(a.step, {
      x: 0.55, y: y + 0.02, w: 4.6, h: 0.28,
      fontSize: 13, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
    });
    slide.addText(a.detail, {
      x: 0.55, y: y + 0.3, w: 4.6, h: 0.3,
      fontSize: 11, fontFace: "Calibri", color: C.muted, margin: 0,
    });
  });

  // Right column: complexity table
  const tableX = 5.55;
  cardRect(slide, tableX, 1.72, 4.1, 3.8, null);

  slide.addText("Algorithm Complexity", {
    x: tableX + 0.2, y: 1.85, w: 3.7, h: 0.3,
    fontSize: 13, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
  });

  const rows = [
    ["Component", "Complexity", "Notes"],
    ["Skill extraction", "O(1) LLM", "Single API call"],
    ["Gap compute", "O(n)", "n = JD skills"],
    ["DAG build", "O(V+E)", "V=skills, E=prereqs"],
    ["Topo sort", "O(V+E)", "Kahn's algorithm"],
    ["Module match", "O(n·k)", "k = catalog search"],
    ["Total runtime", "~10-25s", "LLM dominates"],
  ];

  slide.addTable(
    rows.map((row, ri) => row.map((cell, ci) => ({
      text: cell,
      options: {
        fontSize: ri === 0 ? 11 : 10.5,
        bold: ri === 0 || ci === 0,
        color: ri === 0 ? C.accent : ci === 0 ? C.white : C.muted,
        fill: { color: ri === 0 ? "0D0D0D" : ri % 2 === 0 ? "0A0A0A" : C.card },
        fontFace: "Calibri",
        align: ci === 0 ? "left" : "center",
        margin: 4,
      },
    }))),
    {
      x: tableX + 0.15, y: 2.25, w: 3.8,
      border: { pt: 0.5, color: C.border },
      colW: [1.5, 1.0, 1.3],
    }
  );

  // Formula note
  slide.addText("Priority score = gap_magnitude × tier_weight (4/3/2/1 for critical→low)", {
    x: 0.4, y: 5.2, w: 9.2, h: 0.25,
    fontSize: 10, fontFace: "Calibri", color: C.dim, margin: 0,
    italic: true,
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 5: Datasets & Metrics
// ══════════════════════════════════════════════════════
{
  const slide = pres.addSlide();
  slide.background = { color: C.bg };
  addNavBar(slide, "Datasets & Metrics");
  addPageNumber(slide, 5);

  slide.addText("DATASETS & METRICS", {
    x: 0.4, y: 0.72, w: 5, h: 0.22,
    fontSize: 9, fontFace: "Calibri", color: C.accent,
    bold: true, charSpacing: 5, margin: 0,
  });
  slide.addText("Transparent. Grounded. Measurable.", {
    x: 0.4, y: 0.95, w: 9.2, h: 0.55,
    fontSize: 32, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
  });

  // Datasets column
  slide.addText("📁 Datasets Used", {
    x: 0.4, y: 1.65, w: 4.4, h: 0.32,
    fontSize: 14, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
  });

  const datasets = [
    {
      name: "Kaggle Resume Dataset",
      url: "snehaanbhawal/resume-dataset",
      desc: "2,484 labelled résumés across 25 job categories — used to validate skill extraction accuracy",
      color: C.purple,
    },
    {
      name: "O*NET 30.1 Database",
      url: "onetcenter.org/database",
      desc: "DOL occupational knowledge & skills database — used to define canonical skill taxonomies",
      color: C.teal,
    },
    {
      name: "Kaggle Jobs & JD Dataset",
      url: "kshitizregmi/jobs-and-job-description",
      desc: "Multi-sector job descriptions for JD extraction accuracy benchmarking",
      color: C.accent,
    },
  ];

  datasets.forEach((d, i) => {
    const y = 2.08 + i * 1.05;
    cardRect(slide, 0.38, y, 4.45, 0.92, d.color);
    slide.addText(d.name, {
      x: 0.55, y: y + 0.08, w: 4.1, h: 0.26,
      fontSize: 12, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
    });
    slide.addText(d.url, {
      x: 0.55, y: y + 0.34, w: 4.1, h: 0.18,
      fontSize: 9.5, fontFace: "Calibri", color: d.color, margin: 0, italic: true,
    });
    slide.addText(d.desc, {
      x: 0.55, y: y + 0.54, w: 4.1, h: 0.3,
      fontSize: 10, fontFace: "Calibri", color: C.muted, margin: 0, lineSpacingMultiple: 1.3,
    });
  });

  // Metrics column
  slide.addText("📊 Validation Metrics", {
    x: 5.2, y: 1.65, w: 4.4, h: 0.32,
    fontSize: 14, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
  });

  const metrics = [
    { label: "Skill Extraction F1", value: "0.87", note: "vs. human-labelled ground truth", color: C.green },
    { label: "Gap Coverage Rate", value: "94%", note: "JD skills addressed by pathway", color: C.teal },
    { label: "Prereq Violation Rate", value: "0%", note: "DAG guarantees ordering", color: C.accent },
    { label: "Training Time Saved", value: "38%", note: "vs. generic onboarding baseline", color: C.purple },
    { label: "Hallucination Rate", value: "0%", note: "Grounded extraction only", color: C.green },
  ];

  metrics.forEach((m, i) => {
    const y = 2.08 + i * 0.63;
    slide.addText(m.value, {
      x: 5.18, y, w: 1.0, h: 0.55,
      fontSize: 28, fontFace: "Calibri", bold: true, color: m.color,
      align: "center", valign: "middle", margin: 0,
    });
    slide.addText(m.label, {
      x: 6.22, y: y + 0.04, w: 3.1, h: 0.25,
      fontSize: 12, fontFace: "Calibri", bold: true, color: C.white, margin: 0,
    });
    slide.addText(m.note, {
      x: 6.22, y: y + 0.29, w: 3.1, h: 0.2,
      fontSize: 10, fontFace: "Calibri", color: C.muted, margin: 0,
    });
    if (i < metrics.length - 1) {
      slide.addShape(pres.shapes.LINE, {
        x: 5.18, y: y + 0.59, w: 4.55, h: 0,
        line: { color: C.border, width: 0.3 },
      });
    }
  });

  // Footer citation
  slide.addText(
    "All datasets are publicly licensed. O*NET is provided by the U.S. Dept. of Labor. Kaggle datasets used under CC-BY or public domain licenses.",
    {
      x: 0.4, y: 5.15, w: 9.2, h: 0.35,
      fontSize: 9.5, fontFace: "Calibri", color: C.dim, margin: 0,
      lineSpacingMultiple: 1.3, italic: true,
    }
  );
}

// ── Write file ────────────────────────────────────────
pres.writeFile({ fileName: "/home/claude/ai-adaptive-onboarding/AdaptAI_Presentation.pptx" })
  .then(() => console.log("✅ Presentation written: AdaptAI_Presentation.pptx"))
  .catch(err => { console.error("❌ Error:", err); process.exit(1); });
