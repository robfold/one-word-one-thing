from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
GRILL = SKILLS / "grill-plan"
GLOSSARY = SKILLS / "domain-glossary"
COMBO = SKILLS / "grill-with-glossary"
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    text = read(path)
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    assert match, f"no frontmatter in {path}"
    return match.group(1)


class FrontmatterTest(unittest.TestCase):
    def test_every_skill_is_discoverable(self):
        for skill in (GRILL, GLOSSARY, COMBO):
            meta = frontmatter(skill / "SKILL.md")
            self.assertRegex(meta, rf"(?m)^name: {skill.name}$")
            self.assertRegex(meta, r"(?m)^description: Use when .+")
            self.assertIn("Korean triggers", meta)
            self.assertNotIn("TODO", read(skill / "SKILL.md"))

    def test_only_the_combined_skill_is_user_invoked(self):
        self.assertIn("disable-model-invocation: true", frontmatter(COMBO / "SKILL.md"))
        for skill in (GRILL, GLOSSARY):
            self.assertNotIn("disable-model-invocation", frontmatter(skill / "SKILL.md"))

    def test_skills_stay_small(self):
        for skill in (GRILL, GLOSSARY, COMBO):
            words = re.findall(r"\S+", read(skill / "SKILL.md"))
            self.assertLessEqual(len(words), 700, skill.name)

    def test_references_are_linked_and_present(self):
        for skill in (GRILL, GLOSSARY):
            text = read(skill / "SKILL.md")
            for link in re.findall(r"\]\((references/[^)]+)\)", text):
                self.assertTrue((skill / link).is_file(), link)


class GrillPlanTest(unittest.TestCase):
    def test_workflow_and_tree_are_explicit(self):
        text = read(GRILL / "SKILL.md")
        for phrase in (
            "Read → Map → Ask → Update → Read back → Record",
            "decision tree",
            "frontier",
            "one question per round",
            "recommended answer",
            "Never ask the user for a fact you can look up",
        ):
            self.assertIn(phrase, text)

    def test_recommendation_rule_points_to_intent_interview(self):
        text = read(GRILL / "SKILL.md")
        self.assertIn("intent-interview", text)
        self.assertIn("pulls the answer", text)
        self.assertIn("Intent is fuzzy", text)

    def test_evidence_and_read_back_are_not_invented(self):
        text = read(GRILL / "SKILL.md") + read(GRILL / "references" / "decision-tree.md")
        for phrase in (
            "confirmed facts",
            "inferences",
            "unknowns",
            "decided by the user",
            "still open",
            "Do not record it as the user's answer",
            "Do not recommend without a reason",
            "No recommendation",
        ):
            self.assertIn(phrase, text)

    def test_ui_metadata_invokes_the_skill(self):
        text = read(GRILL / "agents" / "openai.yaml")
        self.assertIn('display_name: "Grill Plan"', text)
        self.assertIn("$grill-plan", text)


class DomainGlossaryTest(unittest.TestCase):
    def test_workflow_and_files_are_explicit(self):
        text = read(GLOSSARY / "SKILL.md")
        for phrase in (
            "Locate → Challenge → Probe → Check → Write → Hand off",
            "GLOSSARY.md",
            "GLOSSARY-MAP.md",
            "edge-case scenario",
            "in the same turn",
        ):
            self.assertIn(phrase, text)

    def test_format_rules_are_complete(self):
        text = read(GLOSSARY / "references" / "glossary-format.md")
        for phrase in (
            "One concept, one name",
            "_Avoid_",
            "Say what it is, not what it does",
            "Project terms only",
            "No implementation",
            "## Map format",
            "## Edge-case scenarios",
        ):
            self.assertIn(phrase, text)

    def test_decisions_are_handed_off_not_reimplemented(self):
        text = read(GLOSSARY / "SKILL.md")
        self.assertIn("$write-adr", text)
        self.assertIn("robfold/architecture-decisions", text)
        self.assertIn("Do not define the ADR format here", text)
        stub = read(GLOSSARY / "references" / "adr-stub.md")
        for phrase in ("Expensive to reverse", "Surprising without context", "A real trade-off", "Status: Proposed", "Never invent"):
            self.assertIn(phrase, stub)

    def test_guesses_are_not_written_as_definitions(self):
        text = read(GLOSSARY / "SKILL.md")
        self.assertIn("Your own inference is a question, not an entry", text)
        self.assertIn("Do not rename terms in the code", text)

    def test_ui_metadata_invokes_the_skill(self):
        text = read(GLOSSARY / "agents" / "openai.yaml")
        self.assertIn('display_name: "Domain Glossary"', text)
        self.assertIn("$domain-glossary", text)


class GrillWithGlossaryTest(unittest.TestCase):
    def test_runs_both_skills(self):
        text = read(COMBO / "SKILL.md")
        for phrase in ("`grill-plan`", "`domain-glossary`", "the stricter one wins", "$intent-interview"):
            self.assertIn(phrase, text)

    def test_ui_metadata_blocks_implicit_invocation(self):
        text = read(COMBO / "agents" / "openai.yaml")
        self.assertIn('display_name: "Grill with Glossary"', text)
        self.assertIn("$grill-with-glossary", text)
        self.assertIn("allow_implicit_invocation: false", text)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE):
            self.assertTrue(path.is_file(), path)

    def test_readmes_share_the_promise_and_install_path(self):
        english = read(README)
        korean = read(README_KO)
        self.assertIn("Stress-test a clear plan one decision at a time", english)
        self.assertIn("shared language in `GLOSSARY.md`", english)
        self.assertIn("분명한 계획을 결정 하나씩 질문으로 검증합니다", korean)
        self.assertIn("공용 용어를 `GLOSSARY.md`에 남깁니다", korean)
        for text in (english, korean):
            self.assertIn("npx skills add robfold/shared-language", text)
            self.assertIn("https://github.com/robfold/shared-language.git", text)
            for skill in ("skills/grill-plan", "skills/domain-glossary", "skills/grill-with-glossary"):
                self.assertIn(skill, text)
        self.assertIn("$grill-plan", english)

    def test_sources_are_attributed(self):
        for text in (read(README), read(README_KO)):
            for phrase in ("mattpocock/skills", "Matt Pocock", "Eric Evans", "Domain-Driven Design"):
                self.assertIn(phrase, text)

    def test_license_is_mit_and_credits_both_authors(self):
        text = read(LICENSE)
        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Matt Pocock", text)
        self.assertIn("Copyright (c) 2026 Rob", text)

    def test_public_files_do_not_leak_private_lanes(self):
        private_lanes = ("Medi" + "builder", "Capi" + "tome")
        forbidden = re.compile(
            "/"
            + r"Users/|[A-Za-z0-9._%+-]+@(gmail|naver|daum)\.com|"
            + "|".join(private_lanes),
            re.IGNORECASE,
        )
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(forbidden.search(text), path)


if __name__ == "__main__":
    unittest.main()
