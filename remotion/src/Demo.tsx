import React from "react";
import {
  AbsoluteFill,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
  Sequence,
  Easing,
} from "remotion";

// ── Design tokens ────────────────────────────────────
const ACCENT = "#FF6B50";
const BG = "#050505";
const CARD = "#111111";
const MUTED = "#555555";
const BORDER = "#1f1f1f";

// ── Spring helper ─────────────────────────────────────
function useFadeUp(frame: number, from: number = 0, delay: number = 0) {
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - delay, fps, config: { stiffness: 80, damping: 20 } });
  return {
    opacity: interpolate(frame - delay, [0, 15], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }),
    transform: `translateY(${interpolate(s, [0, 1], [30, 0])}px)`,
  };
}

// ── Scene 1: Title Card (0–90 frames = 0–3s) ─────────
const TitleScene: React.FC = () => {
  const frame = useCurrentFrame();
  const titleStyle = useFadeUp(frame, 0, 0);
  const subStyle = useFadeUp(frame, 0, 20);
  const badgeStyle = useFadeUp(frame, 0, 40);

  return (
    <AbsoluteFill style={{ backgroundColor: BG, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
      {/* Background radial */}
      <div style={{
        position: "absolute", inset: 0,
        background: "radial-gradient(ellipse 60% 50% at 50% 50%, #1a0e0a 0%, #050505 70%)",
      }} />

      {/* Logo */}
      <div style={{ ...badgeStyle, display: "flex", alignItems: "center", gap: 12, marginBottom: 40 }}>
        <div style={{ width: 48, height: 48, background: ACCENT, borderRadius: 14, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <span style={{ fontSize: 24, fontWeight: 900, color: "#000", fontFamily: "Inter" }}>A</span>
        </div>
        <span style={{ fontSize: 28, fontWeight: 900, fontFamily: "Inter", color: "#fff", letterSpacing: -1 }}>
          Adapt<span style={{ color: ACCENT }}>AI</span>
        </span>
      </div>

      {/* Title */}
      <div style={{ ...titleStyle, textAlign: "center" }}>
        <h1 style={{ fontSize: 96, fontWeight: 900, fontFamily: "Inter", color: "#fff", letterSpacing: -6, lineHeight: 0.9, margin: 0 }}>
          Onboard<br /><span style={{ color: ACCENT }}>smarter.</span>
        </h1>
      </div>

      {/* Sub */}
      <p style={{ ...subStyle, fontSize: 22, color: MUTED, fontFamily: "Inter", marginTop: 32, textAlign: "center", maxWidth: 640 }}>
        AI-Driven Adaptive Learning Pathway Engine
      </p>

      {/* Badge row */}
      <div style={{ ...badgeStyle, display: "flex", gap: 16, marginTop: 48 }}>
        {["LLM Skill Extraction", "Graph-based Pathing", "Real-time Analysis"].map((b) => (
          <div key={b} style={{ padding: "8px 20px", border: `1px solid #333`, borderRadius: 999, fontSize: 13, color: "#888", fontFamily: "Inter", fontWeight: 600 }}>
            {b}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// ── Scene 2: Problem statement (90–180 frames) ────────
const ProblemScene: React.FC = () => {
  const frame = useCurrentFrame();
  const heading = useFadeUp(frame, 0, 0);
  const card1 = useFadeUp(frame, 0, 15);
  const card2 = useFadeUp(frame, 0, 30);

  const problems = [
    { icon: "⏳", title: "Time Wasted", desc: "Experienced hires sit through basics they mastered years ago." },
    { icon: "🌊", title: "Overwhelmed", desc: "Beginners receive advanced modules before building foundations." },
    { icon: "📊", title: "No Personalization", desc: "One-size-fits-all curricula ignore individual skill profiles." },
  ];

  return (
    <AbsoluteFill style={{ backgroundColor: BG, display: "flex", flexDirection: "column", justifyContent: "center", padding: "0 120px" }}>
      <div style={{ ...heading, marginBottom: 48 }}>
        <div style={{ fontSize: 13, fontWeight: 700, color: ACCENT, letterSpacing: 4, textTransform: "uppercase", fontFamily: "Inter", marginBottom: 16 }}>
          The Problem
        </div>
        <h2 style={{ fontSize: 56, fontWeight: 900, color: "#fff", fontFamily: "Inter", letterSpacing: -3, margin: 0, lineHeight: 1 }}>
          Static onboarding<br /><span style={{ color: "#444" }}>wastes everyone's time.</span>
        </h2>
      </div>

      <div style={{ display: "flex", gap: 24 }}>
        {problems.map((p, i) => (
          <div key={p.title} style={{
            ...useFadeUp(frame, 0, 15 + i * 12),
            flex: 1,
            background: CARD,
            border: `1px solid ${BORDER}`,
            borderRadius: 24,
            padding: 32,
          }}>
            <div style={{ fontSize: 40, marginBottom: 16 }}>{p.icon}</div>
            <h3 style={{ fontSize: 22, fontWeight: 800, color: "#fff", fontFamily: "Inter", margin: "0 0 10px 0" }}>{p.title}</h3>
            <p style={{ fontSize: 15, color: MUTED, fontFamily: "Inter", lineHeight: 1.6, margin: 0 }}>{p.desc}</p>
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// ── Scene 3: UI walkthrough (180–330 frames) ──────────
const UIScene: React.FC = () => {
  const frame = useCurrentFrame();
  const heading = useFadeUp(frame, 0, 0);
  const ui = useFadeUp(frame, 0, 20);

  const modules = [
    { id: "01", title: "Python for Data Analysis", level: "Intermediate", hours: "10h", domain: "Technical", color: "#818cf8" },
    { id: "02", title: "Machine Learning Fundamentals", level: "Intermediate", hours: "16h", domain: "Technical", color: "#818cf8" },
    { id: "03", title: "Product Analytics & Metrics", level: "Intermediate", hours: "8h", domain: "Business", color: "#2dd4bf" },
    { id: "04", title: "Strategic Thinking", level: "Advanced", hours: "6h", domain: "Soft Skills", color: "#c084fc" },
  ];

  const barWidth = interpolate(frame, [10, 60], [0, 72], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });

  return (
    <AbsoluteFill style={{ backgroundColor: BG, display: "flex", alignItems: "center", padding: "0 80px", gap: 60 }}>
      {/* Left: description */}
      <div style={{ flex: "0 0 400px" }}>
        <div style={{ ...heading }}>
          <div style={{ fontSize: 12, fontWeight: 700, color: ACCENT, letterSpacing: 4, textTransform: "uppercase", fontFamily: "Inter", marginBottom: 16 }}>
            The Solution
          </div>
          <h2 style={{ fontSize: 48, fontWeight: 900, color: "#fff", fontFamily: "Inter", letterSpacing: -2, margin: "0 0 20px 0", lineHeight: 1 }}>
            Personalized<br />pathways,<br /><span style={{ color: ACCENT }}>instantly.</span>
          </h2>
          <p style={{ fontSize: 16, color: MUTED, fontFamily: "Inter", lineHeight: 1.7, margin: 0 }}>
            Our adaptive engine parses résumés and job descriptions, computes skill gaps, and generates a topologically sorted learning path in under 30 seconds.
          </p>

          {/* Metrics */}
          <div style={{ display: "flex", gap: 24, marginTop: 36 }}>
            {[{ val: "72%", label: "Gap coverage" }, { val: "40h", label: "Training time" }, { val: "6", label: "Skills skipped" }].map(m => (
              <div key={m.label} style={{ textAlign: "center" }}>
                <div style={{ fontSize: 36, fontWeight: 900, color: ACCENT, fontFamily: "Inter" }}>{m.val}</div>
                <div style={{ fontSize: 11, color: MUTED, fontFamily: "Inter", fontWeight: 700, textTransform: "uppercase", letterSpacing: 2 }}>{m.label}</div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Right: simulated UI */}
      <div style={{ ...ui, flex: 1 }}>
        <div style={{ background: CARD, border: `1px solid ${BORDER}`, borderRadius: 24, overflow: "hidden" }}>
          {/* Header */}
          <div style={{ padding: "20px 24px", borderBottom: `1px solid ${BORDER}`, display: "flex", alignItems: "center", justifyContent: "space-between" }}>
            <div>
              <div style={{ fontSize: 11, color: ACCENT, fontWeight: 700, letterSpacing: 3, textTransform: "uppercase", fontFamily: "Inter" }}>Onboarding Report</div>
              <div style={{ fontSize: 18, fontWeight: 800, color: "#fff", fontFamily: "Inter", marginTop: 4 }}>Sarah Chen → ML Engineer</div>
            </div>
            <div style={{ background: ACCENT, color: "#000", padding: "6px 16px", borderRadius: 8, fontSize: 12, fontWeight: 700, fontFamily: "Inter" }}>
              {Math.round(barWidth)}% coverage
            </div>
          </div>
          {/* Modules list */}
          <div style={{ padding: "16px 24px" }}>
            {modules.map((m, i) => {
              const mStyle = useFadeUp(frame, 0, 25 + i * 8);
              return (
                <div key={m.id} style={{
                  ...mStyle,
                  display: "flex", alignItems: "center", gap: 16,
                  padding: "14px 0",
                  borderBottom: i < modules.length - 1 ? `1px solid ${BORDER}` : "none",
                }}>
                  <div style={{ width: 28, height: 28, borderRadius: "50%", background: "#1a1a1a", display: "flex", alignItems: "center", justifyContent: "center", fontSize: 11, fontWeight: 700, color: MUTED, fontFamily: "Inter", flexShrink: 0 }}>
                    {m.id}
                  </div>
                  <div style={{ flex: 1 }}>
                    <div style={{ fontSize: 14, fontWeight: 700, color: "#fff", fontFamily: "Inter" }}>{m.title}</div>
                    <div style={{ fontSize: 11, color: MUTED, fontFamily: "Inter", marginTop: 2 }}>{m.level}</div>
                  </div>
                  <div style={{ fontSize: 11, color: m.color, fontWeight: 700, fontFamily: "Inter", background: `${m.color}20`, padding: "3px 10px", borderRadius: 999 }}>{m.domain}</div>
                  <div style={{ fontSize: 12, color: MUTED, fontFamily: "Inter", fontWeight: 600, minWidth: 30, textAlign: "right" }}>{m.hours}</div>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ── Scene 4: Architecture (330–390 frames) ────────────
const ArchScene: React.FC = () => {
  const frame = useCurrentFrame();
  const heading = useFadeUp(frame, 0, 0);
  const steps = [
    { n: "1", label: "LLM Parsing", desc: "OpenRouter → Llama 3.1 extracts skills from raw text", color: "#818cf8" },
    { n: "2", label: "Gap Analysis", desc: "Vectorized diff → proficiency vs requirement delta", color: ACCENT },
    { n: "3", label: "Graph Build", desc: "Directed acyclic skill dependency graph (DAG)", color: "#2dd4bf" },
    { n: "4", label: "Kahn's Sort", desc: "Topological sort with priority tie-breaking", color: "#c084fc" },
    { n: "5", label: "Pathway", desc: "Personalized, prerequisite-ordered training roadmap", color: "#22c55e" },
  ];

  return (
    <AbsoluteFill style={{ backgroundColor: BG, display: "flex", flexDirection: "column", justifyContent: "center", padding: "0 120px" }}>
      <div style={{ ...heading, marginBottom: 48 }}>
        <div style={{ fontSize: 12, fontWeight: 700, color: ACCENT, letterSpacing: 4, textTransform: "uppercase", fontFamily: "Inter", marginBottom: 16 }}>
          Architecture
        </div>
        <h2 style={{ fontSize: 52, fontWeight: 900, color: "#fff", fontFamily: "Inter", letterSpacing: -3, margin: 0, lineHeight: 1 }}>
          5-step adaptive<br /><span style={{ color: "#444" }}>pathing algorithm.</span>
        </h2>
      </div>

      <div style={{ display: "flex", gap: 0, alignItems: "stretch" }}>
        {steps.map((s, i) => (
          <div key={s.n} style={{ display: "flex", alignItems: "center" }}>
            <div style={{
              ...useFadeUp(frame, 0, i * 10),
              background: CARD,
              border: `1px solid ${BORDER}`,
              borderRadius: 20,
              padding: "24px 20px",
              textAlign: "center",
              width: 160,
              borderTop: `3px solid ${s.color}`,
            }}>
              <div style={{ fontSize: 32, fontWeight: 900, color: s.color, fontFamily: "Inter", marginBottom: 8 }}>{s.n}</div>
              <div style={{ fontSize: 14, fontWeight: 800, color: "#fff", fontFamily: "Inter", marginBottom: 8 }}>{s.label}</div>
              <div style={{ fontSize: 11, color: MUTED, fontFamily: "Inter", lineHeight: 1.5 }}>{s.desc}</div>
            </div>
            {i < steps.length - 1 && (
              <div style={{ width: 20, height: 1, background: "#333", flexShrink: 0 }} />
            )}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};

// ── Scene 5: CTA (390–450 frames) ─────────────────────
const CTAScene: React.FC = () => {
  const frame = useCurrentFrame();
  const content = useFadeUp(frame, 0, 0);

  return (
    <AbsoluteFill style={{ backgroundColor: BG, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center" }}>
      <div style={{ position: "absolute", inset: 0, background: "radial-gradient(ellipse 50% 40% at 50% 50%, #1a0e0a 0%, #050505 70%)" }} />

      <div style={{ ...content, textAlign: "center", position: "relative", zIndex: 10 }}>
        <div style={{ fontSize: 96, fontWeight: 900, color: "#fff", fontFamily: "Inter", letterSpacing: -5, lineHeight: 0.9, marginBottom: 32 }}>
          Let's<br /><span style={{ color: ACCENT }}>build.</span>
        </div>
        <p style={{ fontSize: 20, color: MUTED, fontFamily: "Inter", marginBottom: 40 }}>
          AI-Adaptive Onboarding Engine · github.com/adaptai
        </p>
        <div style={{ display: "flex", gap: 20, justifyContent: "center" }}>
          {["FastAPI Backend", "OpenRouter LLM", "Graph Pathing", "Midnight UI"].map(tag => (
            <div key={tag} style={{ padding: "8px 18px", border: "1px solid #333", borderRadius: 999, fontSize: 13, color: "#888", fontFamily: "Inter", fontWeight: 600 }}>{tag}</div>
          ))}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ── Main composition ──────────────────────────────────
export const AdaptAIDemo: React.FC = () => {
  return (
    <AbsoluteFill>
      <Sequence from={0} durationInFrames={90}><TitleScene /></Sequence>
      <Sequence from={90} durationInFrames={90}><ProblemScene /></Sequence>
      <Sequence from={180} durationInFrames={150}><UIScene /></Sequence>
      <Sequence from={330} durationInFrames={60}><ArchScene /></Sequence>
      <Sequence from={390} durationInFrames={60}><CTAScene /></Sequence>
    </AbsoluteFill>
  );
};
