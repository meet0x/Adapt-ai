"""
Adaptive Pathing Engine
=======================
Core algorithm for the AI-Adaptive Onboarding system.

Architecture:
  1. Receive extracted skills from resume  → {skill: proficiency 0-10}
  2. Receive required skills from JD       → {skill: required_level 0-10}
  3. Compute skill gaps                    → sorted by gap severity
  4. Match gaps to course catalog modules  → keyword + semantic matching
  5. Build dependency graph               → directed acyclic graph (DAG)
  6. Topological sort                     → respects prerequisites
  7. Prune already-known content          → skip if current_level >= 80% of required
  8. Produce learning pathway             → ordered, time-estimated list

This algorithm is fully original and works on ANY catalog,
not hard-coded to specific roles.
"""

from __future__ import annotations

import json
import re
from collections import defaultdict, deque
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, List, Optional, Set, Tuple

from course_catalog import (
    COURSE_CATALOG,
    get_module_by_id,
    search_modules,
)


# ─────────────────────────────────────────────────────────────
# Data Models
# ─────────────────────────────────────────────────────────────

@dataclass
class SkillProfile:
    """Represents the hire's current or required skill state."""
    skills: Dict[str, float]          # skill_name → level (0-10)
    raw_text: str = ""
    source: str = "resume"            # "resume" | "jd"
    domain_hints: List[str] = field(default_factory=list)


@dataclass
class SkillGap:
    """A single identified gap between current and required level."""
    skill_name: str
    current_level: float              # 0-10
    required_level: float             # 0-10
    gap_magnitude: float              # required - current
    gap_percentage: float             # (gap / required) * 100
    priority: str                     # "critical" | "high" | "medium" | "low"
    matched_modules: List[str]        # module IDs that address this gap
    reasoning: str                    # WHY this gap matters


@dataclass
class LearningModule:
    """A single course/module in the learning pathway."""
    module_id: str
    title: str
    skill_area: str
    domain: str
    level_label: str
    duration_hours: float
    description: str
    learning_outcomes: List[str]
    addresses_gap: str                # which gap this resolves
    gap_magnitude: float
    position: int                     # order in pathway
    is_prerequisite: bool = False     # added as dependency, not primary gap


@dataclass
class LearningPathway:
    """The complete personalised training roadmap."""
    hire_name: str
    target_role: str
    total_modules: int
    total_hours: float
    estimated_weeks: float            # at 8h/week
    competency_coverage: float        # % of gaps fully addressed
    gaps: List[SkillGap]
    modules: List[LearningModule]
    skipped_skills: List[str]         # skills already at required level
    reasoning_trace: List[str]        # step-by-step explanation of decisions
    executive_summary: str


# ─────────────────────────────────────────────────────────────
# Priority Thresholds
# ─────────────────────────────────────────────────────────────

def _classify_priority(gap_magnitude: float, required_level: float) -> str:
    pct = (gap_magnitude / max(required_level, 1)) * 100
    if pct >= 80:
        return "critical"
    if pct >= 50:
        return "high"
    if pct >= 25:
        return "medium"
    return "low"


# ─────────────────────────────────────────────────────────────
# Skill-to-Module Matcher
# ─────────────────────────────────────────────────────────────

def _match_modules_for_skill(
    skill_name: str,
    current_level: float,
    required_level: float,
) -> List[str]:
    """
    Returns ordered list of module IDs that address this skill gap,
    picking only the modules whose level is appropriate for the learner.
    """
    candidates = search_modules(skill_name)
    selected = []

    # Determine which levels the learner needs
    # current 0-3 → needs beginner + intermediate
    # current 4-6 → needs intermediate
    # current 7+  → needs advanced only
    needed_levels: Set[int] = set()
    if current_level < 4:
        needed_levels = {1, 2, 3}
    elif current_level < 7:
        needed_levels = {2, 3}
    else:
        needed_levels = {3}

    # Also constrain by required level
    if required_level <= 3:
        needed_levels &= {1}
    elif required_level <= 6:
        needed_levels &= {1, 2}
    # else: keep all

    for module in candidates[:5]:  # top-5 matches
        if module["level"] in needed_levels:
            selected.append(module["id"])

    # If nothing matched at precise levels, relax and take top match
    if not selected and candidates:
        selected.append(candidates[0]["id"])

    return selected


# ─────────────────────────────────────────────────────────────
# Prerequisite Graph & Topological Sort
# ─────────────────────────────────────────────────────────────

def _build_dependency_graph(module_ids: List[str]) -> Tuple[Dict, Dict]:
    """
    Given a list of required module IDs, expand with prerequisites
    and return adjacency lists for topological sort.
    Returns (in_degree, adjacency) dicts.
    """
    all_ids: Set[str] = set(module_ids)
    # Expand prerequisites recursively
    queue = deque(module_ids)
    visited: Set[str] = set()

    while queue:
        mid = queue.popleft()
        if mid in visited:
            continue
        visited.add(mid)
        module = get_module_by_id(mid)
        if not module:
            continue
        for prereq in module.get("prerequisites", []):
            if prereq not in all_ids:
                all_ids.add(prereq)
                queue.append(prereq)

    # Build graph
    in_degree: Dict[str, int] = defaultdict(int)
    adjacency: Dict[str, List[str]] = defaultdict(list)

    for mid in all_ids:
        in_degree[mid] = in_degree.get(mid, 0)  # ensure key exists
        module = get_module_by_id(mid)
        if not module:
            continue
        for prereq in module.get("prerequisites", []):
            if prereq in all_ids:
                adjacency[prereq].append(mid)
                in_degree[mid] += 1

    return dict(in_degree), dict(adjacency)


def _topological_sort(
    module_ids: List[str],
    priority_map: Dict[str, float],
) -> List[str]:
    """
    Kahn's algorithm with priority tie-breaking.
    Higher-priority (bigger gap) modules come first when in-degree is equal.
    Returns ordered list of module IDs.
    """
    in_degree, adjacency = _build_dependency_graph(module_ids)
    all_ids = set(in_degree.keys()) | set(module_ids)

    # Initialise in-degree for all nodes
    for mid in all_ids:
        if mid not in in_degree:
            in_degree[mid] = 0

    # Priority queue (use sorted list for determinism)
    ready = sorted(
        [mid for mid in all_ids if in_degree[mid] == 0],
        key=lambda x: -priority_map.get(x, 0),
    )

    result = []
    while ready:
        # Pick highest-priority ready node
        current = ready.pop(0)
        result.append(current)

        for neighbour in adjacency.get(current, []):
            in_degree[neighbour] -= 1
            if in_degree[neighbour] == 0:
                ready.append(neighbour)
                ready.sort(key=lambda x: -priority_map.get(x, 0))

    return result


# ─────────────────────────────────────────────────────────────
# Main Engine
# ─────────────────────────────────────────────────────────────

class AdaptiveEngine:
    """
    Original implementation of the Adaptive Pathing algorithm.

    Usage:
        engine = AdaptiveEngine()
        pathway = engine.generate(resume_skills, jd_skills,
                                  hire_name="Alice", target_role="ML Engineer")
    """

    SKIP_THRESHOLD = 0.8  # skip module if current >= 80% of required

    def __init__(self):
        self.catalog = COURSE_CATALOG
        self._trace: List[str] = []

    def _log(self, msg: str):
        self._trace.append(msg)

    def generate(
        self,
        resume_skills: Dict[str, float],
        jd_skills: Dict[str, float],
        hire_name: str = "New Hire",
        target_role: str = "Target Role",
    ) -> LearningPathway:
        """End-to-end pathway generation."""
        self._trace = []
        self._log(f"[INIT] Generating pathway for '{hire_name}' → '{target_role}'")
        self._log(f"[INPUT] Resume skills detected: {len(resume_skills)}")
        self._log(f"[INPUT] JD requirements: {len(jd_skills)}")

        # Step 1: Compute gaps
        gaps, skipped = self._compute_gaps(resume_skills, jd_skills)
        self._log(f"[GAPS] Identified {len(gaps)} skill gaps, {len(skipped)} skills already sufficient")

        if not gaps:
            self._log("[RESULT] No significant gaps found — hire appears fully qualified.")
            return LearningPathway(
                hire_name=hire_name,
                target_role=target_role,
                total_modules=0,
                total_hours=0,
                estimated_weeks=0,
                competency_coverage=100.0,
                gaps=[],
                modules=[],
                skipped_skills=skipped,
                reasoning_trace=self._trace,
                executive_summary=f"{hire_name} meets all requirements for {target_role}. No training required.",
            )

        # Step 2: Match gaps to modules
        module_id_set, priority_map = self._match_gaps_to_modules(gaps)
        self._log(f"[MATCH] Matched to {len(module_id_set)} unique modules before prerequisite expansion")

        # Step 3: Topological sort (respects prerequisites)
        ordered_ids = _topological_sort(list(module_id_set), priority_map)
        self._log(f"[SORT] Final ordered pathway: {len(ordered_ids)} modules (including prerequisites)")

        # Step 4: Build module list
        modules = self._build_module_list(ordered_ids, gaps, module_id_set)

        # Step 5: Compute metrics
        total_hours = sum(m.duration_hours for m in modules)
        coverage = min(100.0, (len(gaps) / max(len(jd_skills), 1)) * 100)

        summary = self._generate_summary(hire_name, target_role, gaps, modules, skipped)
        self._log(f"[DONE] Pathway complete. {len(modules)} modules, {total_hours:.1f}h total")

        return LearningPathway(
            hire_name=hire_name,
            target_role=target_role,
            total_modules=len(modules),
            total_hours=total_hours,
            estimated_weeks=round(total_hours / 8, 1),
            competency_coverage=coverage,
            gaps=gaps,
            modules=modules,
            skipped_skills=skipped,
            reasoning_trace=self._trace,
            executive_summary=summary,
        )

    def _compute_gaps(
        self,
        resume_skills: Dict[str, float],
        jd_skills: Dict[str, float],
    ) -> Tuple[List[SkillGap], List[str]]:
        gaps: List[SkillGap] = []
        skipped: List[str] = []

        for skill, required_level in jd_skills.items():
            current = resume_skills.get(skill, 0.0)
            # Also check partial name matches (e.g., "Python" vs "python programming")
            if current == 0.0:
                for r_skill, r_level in resume_skills.items():
                    if skill.lower() in r_skill.lower() or r_skill.lower() in skill.lower():
                        current = max(current, r_level)
                        break

            threshold = required_level * self.SKIP_THRESHOLD
            if current >= threshold:
                skipped.append(skill)
                self._log(f"  [SKIP] '{skill}': current={current:.1f} ≥ {threshold:.1f} (80% of required {required_level:.1f})")
                continue

            gap = required_level - current
            pct = (gap / max(required_level, 1)) * 100
            priority = _classify_priority(gap, required_level)

            # Match to modules
            matched = _match_modules_for_skill(skill, current, required_level)

            reasoning = (
                f"Current proficiency: {current:.0f}/10. "
                f"Required: {required_level:.0f}/10. "
                f"Gap of {gap:.1f} points ({pct:.0f}%) classified as {priority.upper()}."
            )

            gaps.append(SkillGap(
                skill_name=skill,
                current_level=current,
                required_level=required_level,
                gap_magnitude=gap,
                gap_percentage=pct,
                priority=priority,
                matched_modules=matched,
                reasoning=reasoning,
            ))
            self._log(f"  [GAP] '{skill}': {current:.1f}→{required_level:.1f} | priority={priority} | modules={matched}")

        # Sort: critical > high > medium > low, then by magnitude
        priority_order = {"critical": 4, "high": 3, "medium": 2, "low": 1}
        gaps.sort(key=lambda g: (priority_order.get(g.priority, 0), g.gap_magnitude), reverse=True)
        return gaps, skipped

    def _match_gaps_to_modules(
        self,
        gaps: List[SkillGap],
    ) -> Tuple[Set[str], Dict[str, float]]:
        module_id_set: Set[str] = set()
        priority_map: Dict[str, float] = {}

        for gap in gaps:
            for mid in gap.matched_modules:
                module_id_set.add(mid)
                # Priority = gap_magnitude scaled by priority tier
                tier = {"critical": 4, "high": 3, "medium": 2, "low": 1}.get(gap.priority, 1)
                priority_map[mid] = max(priority_map.get(mid, 0), gap.gap_magnitude * tier)

        return module_id_set, priority_map

    def _build_module_list(
        self,
        ordered_ids: List[str],
        gaps: List[SkillGap],
        primary_ids: Set[str],
    ) -> List[LearningModule]:
        # Build reverse map: module_id → gap
        module_to_gap: Dict[str, SkillGap] = {}
        for gap in gaps:
            for mid in gap.matched_modules:
                module_to_gap[mid] = gap

        modules = []
        for position, mid in enumerate(ordered_ids, 1):
            catalog_entry = get_module_by_id(mid)
            if not catalog_entry:
                continue
            gap = module_to_gap.get(mid)
            modules.append(LearningModule(
                module_id=mid,
                title=catalog_entry["title"],
                skill_area=catalog_entry["skill_area"],
                domain=catalog_entry["domain"],
                level_label=catalog_entry["level_label"],
                duration_hours=catalog_entry["duration_hours"],
                description=catalog_entry["description"],
                learning_outcomes=catalog_entry["learning_outcomes"],
                addresses_gap=gap.skill_name if gap else "prerequisite",
                gap_magnitude=gap.gap_magnitude if gap else 0.0,
                position=position,
                is_prerequisite=(mid not in primary_ids),
            ))
        return modules

    def _generate_summary(
        self,
        hire_name: str,
        target_role: str,
        gaps: List[SkillGap],
        modules: List[LearningModule],
        skipped: List[str],
    ) -> str:
        critical_gaps = [g for g in gaps if g.priority == "critical"]
        total_hours = sum(m.duration_hours for m in modules)
        weeks = total_hours / 8

        summary_parts = [
            f"{hire_name} is being onboarded as {target_role}.",
            f"Analysis identified {len(gaps)} skill gaps and {len(skipped)} areas where the hire already meets requirements.",
        ]
        if critical_gaps:
            names = ", ".join(g.skill_name for g in critical_gaps[:3])
            summary_parts.append(f"Critical gaps requiring immediate attention: {names}.")
        if skipped:
            summary_parts.append(f"Training skipped for {len(skipped)} known skills, saving time.")
        summary_parts.append(
            f"The personalised pathway comprises {len(modules)} modules ({total_hours:.0f} hours, "
            f"~{weeks:.1f} weeks at 8h/week)."
        )
        return " ".join(summary_parts)


# ─────────────────────────────────────────────────────────────
# Serialization Helper
# ─────────────────────────────────────────────────────────────

def pathway_to_dict(pathway: LearningPathway) -> Dict[str, Any]:
    """Convert pathway dataclass to JSON-serializable dict."""
    return {
        "hire_name": pathway.hire_name,
        "target_role": pathway.target_role,
        "executive_summary": pathway.executive_summary,
        "metrics": {
            "total_modules": pathway.total_modules,
            "total_hours": pathway.total_hours,
            "estimated_weeks": pathway.estimated_weeks,
            "competency_coverage": pathway.competency_coverage,
            "gaps_identified": len(pathway.gaps),
            "skills_already_known": len(pathway.skipped_skills),
        },
        "gaps": [
            {
                "skill": g.skill_name,
                "current_level": g.current_level,
                "required_level": g.required_level,
                "gap_magnitude": g.gap_magnitude,
                "gap_percentage": g.gap_percentage,
                "priority": g.priority,
                "reasoning": g.reasoning,
            }
            for g in pathway.gaps
        ],
        "learning_pathway": [
            {
                "position": m.position,
                "module_id": m.module_id,
                "title": m.title,
                "skill_area": m.skill_area,
                "domain": m.domain,
                "level": m.level_label,
                "duration_hours": m.duration_hours,
                "description": m.description,
                "learning_outcomes": m.learning_outcomes,
                "addresses_gap": m.addresses_gap,
                "is_prerequisite": m.is_prerequisite,
            }
            for m in pathway.modules
        ],
        "skipped_skills": pathway.skipped_skills,
        "reasoning_trace": pathway.reasoning_trace,
    }
