from pathlib import Path
import json
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
POKE = SKILLS / "poke-holes"
KEEPER = SKILLS / "term-keeper"
COMBO = SKILLS / "poke-holes-with-terms"
ALL = (POKE, KEEPER, COMBO)
WITH_SOURCES = (POKE, KEEPER)
README = ROOT / "README.md"
README_KO = ROOT / "README.ko.md"
LICENSE = ROOT / "LICENSE"
PLUGIN = ROOT / ".claude-plugin" / "plugin.json"
MARKET = ROOT / ".claude-plugin" / "marketplace.json"
KO_LINE = "에이전트가 읽는 정본은 [SKILL.md](SKILL.md)다. 이 파일은 같은 내용을 사람이 읽도록 옮긴 것이다."


def read(path):
    return path.read_text(encoding="utf-8")


def frontmatter(path):
    match = re.match(r"^---\n(.*?)\n---\n", read(path), re.DOTALL)
    assert match, f"no frontmatter in {path}"
    return match.group(1)


def without_fences(text):
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def heading_counts(path):
    text = without_fences(read(path))
    return (
        len(re.findall(r"(?m)^## ", text)),
        len(re.findall(r"(?m)^### ", text)),
    )


def section(text, heading):
    match = re.search(rf"(?ms)^## {re.escape(heading)}\n(.*?)(?=^## |\Z)", text)
    assert match, f"no section {heading}"
    return match.group(1)


def words(path):
    return len(re.findall(r"\S+", read(path)))


class FrontmatterTest(unittest.TestCase):
    def test_every_skill_is_discoverable(self):
        for skill in ALL:
            meta = frontmatter(skill / "SKILL.md")
            self.assertRegex(meta, rf"(?m)^name: {skill.name}$")
            description = re.search(r"(?m)^description: (.+)$", meta).group(1)
            self.assertIn("Use ", description)
            self.assertIn("Korean triggers", description)
            self.assertNotIn(": ", description, "plain YAML scalar must not hold ': '")
            self.assertNotIn("TODO", read(skill / "SKILL.md"))

    def test_only_the_combined_skill_is_user_invoked(self):
        self.assertIn("disable-model-invocation: true", frontmatter(COMBO / "SKILL.md"))
        for skill in (POKE, KEEPER):
            self.assertNotIn("disable-model-invocation", frontmatter(skill / "SKILL.md"))

    def test_skills_stay_small(self):
        for skill in ALL:
            self.assertLessEqual(words(skill / "SKILL.md"), 900, skill.name)

    def test_house_shape(self):
        for skill in ALL:
            text = read(skill / "SKILL.md")
            self.assertRegex(text, r"fails in three ways:\n\n- \*\*.+\n- \*\*.+\n- \*\*.+")
            self.assertIn("\n## Steps\n", text)
            self.assertIn("\n### 1. ", text)
            self.assertIn("\n## Rules that hold at every size\n", text)
            self.assertIn("\n## Sources\n", text)


class KoreanTextTest(unittest.TestCase):
    def test_korean_skill_mirrors_the_english_one(self):
        for skill in ALL:
            ko = skill / "SKILL.ko.md"
            self.assertTrue(ko.is_file(), ko)
            text = read(ko)
            self.assertFalse(text.startswith("---"), "SKILL.ko.md must not carry frontmatter")
            self.assertTrue(text.startswith("# ") and "(한국어)" in text.splitlines()[0], ko)
            self.assertIn(KO_LINE, text)
            self.assertEqual(heading_counts(skill / "SKILL.md"), heading_counts(ko), skill.name)

    def test_korean_sources_mirror_the_english_ones(self):
        for skill in WITH_SOURCES:
            en = skill / "references" / "sources.md"
            ko = skill / "references" / "sources.ko.md"
            self.assertTrue(ko.is_file(), ko)
            self.assertEqual(heading_counts(en), heading_counts(ko), skill.name)


class SourcesTest(unittest.TestCase):
    def test_reading_names_the_books_and_upstream_is_credited(self):
        books = {
            POKE: ("Software Architecture: The Hard Parts",),
            KEEPER: (
                "Domain-Driven Design: Tackling Complexity in the Heart of Software",
                "Learning Domain-Driven Design",
            ),
        }
        for skill, titles in books.items():
            text = read(skill / "references" / "sources.md")
            reading = section(text, "Reading")
            self.assertIn("O'Reilly Learning", reading)
            self.assertIn("the authors do not make that claim", reading)
            for title in titles:
                self.assertIn(title, reading)
            self.assertIn("| Rule | What happened |", section(text, "Practice"))
            self.assertIn("| Rule | Reason |", section(text, "Practice"))
            self.assertIn("mattpocock/skills", section(text, "Upstream"))
            self.assertIn("bbadaa6", section(text, "Upstream"))

    def test_every_relative_link_resolves(self):
        files = []
        for skill in ALL:
            files += [skill / "SKILL.md", skill / "SKILL.ko.md"]
            files += sorted((skill / "references").glob("*.md")) if (skill / "references").is_dir() else []
        files += [README, README_KO]
        for path in files:
            for target in re.findall(r"\]\(([^)\s]+)\)", without_fences(read(path))):
                if re.match(r"[a-z]+:", target) or target.startswith("#"):
                    continue
                resolved = (path.parent / target.split("#")[0]).resolve()
                self.assertTrue(resolved.exists(), f"{path.relative_to(ROOT)} -> {target}")


class PokeHolesTest(unittest.TestCase):
    def test_steps_and_tree_are_explicit(self):
        text = read(POKE / "SKILL.md")
        for phrase in (
            "**decision**",
            "**prerequisites**",
            "**frontier**",
            "**hard to change later**",
            "**one question per round**",
            "**recommended answer**",
            "what it gives up",
            "Never ask the user for a fact you can look up",
        ):
            self.assertIn(phrase, text)

    def test_recommendation_rule_clarifies_the_goal_first(self):
        """Given a fuzzy request, when a recommendation would lead the user, then the skill asks for the desired outcome."""
        text = read(POKE / "SKILL.md")
        self.assertIn("ask what outcome the user wants without suggesting an answer", text)
        self.assertIn("pulls the answer", text)
        self.assertIn("If the intent is fuzzy", text)

    def test_read_back_labels_and_hand_off(self):
        text = read(POKE / "SKILL.md")
        for phrase in ("**user**", "**range**", "**open**", "$write-adr", "Build nothing before the user confirms"):
            self.assertIn(phrase, text)

    def test_tree_reference_holds_the_order_and_the_stop_rule(self):
        text = read(POKE / "references" / "decision-tree.md")
        for phrase in (
            "if A changes, could B have to change?",
            "what the result is for",
            "A goal nobody can measure is defined too vaguely",
            "## Order of questions",
            "## Context",
            "## Stop rule",
        ):
            self.assertIn(phrase, text)

    def test_question_reference_holds_format_and_answers(self):
        text = read(POKE / "references" / "questions.md")
        for phrase in (
            "It stands on its own",
            "Bottom line first",
            "mutually exclusive and collectively exhaustive",
            "No recommendation: I have no evidence either way",
            "No selling",
            "Do not record it as the user's answer",
            "## Facts versus decisions",
            "## Answers",
        ):
            self.assertIn(phrase, text)

    def test_ui_metadata_invokes_the_skill(self):
        text = read(POKE / "agents" / "openai.yaml")
        self.assertIn('display_name: "Poke Holes"', text)
        self.assertIn("$poke-holes", text)


class TermKeeperTest(unittest.TestCase):
    def test_steps_and_files_are_explicit(self):
        text = read(KEEPER / "SKILL.md")
        for phrase in (
            "GLOSSARY.md",
            "GLOSSARY-MAP.md",
            "edge-case scenario",
            "in the same turn",
            "A name you have not checked is a guess",
            "**Your own inference is a question, not an entry.**",
            "**unsettled**",
        ):
            self.assertIn(phrase, text)

    def test_format_rules_are_complete(self):
        text = read(KEEPER / "references" / "glossary-format.md")
        for phrase in (
            "One concept, one name",
            "One name, one concept",
            "_Avoid_",
            "Say what it is, not what it does",
            "Project terms only",
            "No implementation",
            "## Map format",
        ):
            self.assertIn(phrase, text)

    def test_scenarios_reference_tests_terms_out_loud(self):
        text = read(KEEPER / "references" / "scenarios.md")
        for heading in ("## Say it out loud", "## Build a scenario", "## Past the happy path", "## Where behaviour goes"):
            self.assertIn(heading, text)

    def test_decisions_are_handed_off_not_reimplemented(self):
        text = read(KEEPER / "SKILL.md")
        self.assertIn("$write-adr", text)
        self.assertIn("robfold/architecture-decisions", text)
        self.assertIn("Do not define the ADR format here", text)
        stub = read(KEEPER / "references" / "adr-stub.md")
        for phrase in ("Expensive to reverse", "Surprising without context", "A real trade-off", "Status: Proposed", "Never invent"):
            self.assertIn(phrase, stub)

    def test_renames_are_listed_not_made(self):
        text = read(KEEPER / "SKILL.md")
        self.assertIn("List the renames", text)
        self.assertIn("Do not make them", text)

    def test_ui_metadata_invokes_the_skill(self):
        text = read(KEEPER / "agents" / "openai.yaml")
        self.assertIn('display_name: "Term Keeper"', text)
        self.assertIn("$term-keeper", text)


class PokeHolesWithTermsTest(unittest.TestCase):
    def test_runs_both_skills(self):
        """Given a combined session, when the two skills are applied, then their shared stop rule preserves the goal question."""
        text = read(COMBO / "SKILL.md")
        for phrase in ("`poke-holes`", "`term-keeper`", "the stricter one wins", "Ask what outcome the user wants"):
            self.assertIn(phrase, text)

    def test_ui_metadata_blocks_implicit_invocation(self):
        text = read(COMBO / "agents" / "openai.yaml")
        self.assertIn('display_name: "Poke Holes with Terms"', text)
        self.assertIn("$poke-holes-with-terms", text)
        self.assertIn("allow_implicit_invocation: false", text)


class PublicSurfaceTest(unittest.TestCase):
    def test_public_files_exist(self):
        for path in (README, README_KO, LICENSE, PLUGIN, MARKET):
            self.assertTrue(path.is_file(), path)

    def test_plugin_manifests_parse(self):
        plugin = json.loads(read(PLUGIN))
        self.assertEqual(plugin["name"], "one-word-one-thing")
        self.assertEqual(plugin["version"], "0.3.0")
        self.assertEqual(plugin["license"], "MIT")
        self.assertEqual(plugin["repository"], "https://github.com/robfold/one-word-one-thing")
        market = json.loads(read(MARKET))
        self.assertEqual(market["name"], "one-word-one-thing")
        self.assertEqual([p["name"] for p in market["plugins"]], ["one-word-one-thing"])
        self.assertEqual(market["plugins"][0]["source"], "./")

    def test_readmes_share_the_promise_and_install_paths(self):
        english = read(README)
        korean = read(README_KO)
        self.assertIn("Stress-test a clear plan one decision at a time", english)
        self.assertIn("shared language in `GLOSSARY.md`", english)
        self.assertIn("분명한 계획을 결정 하나씩 질문으로 검증하고", korean)
        self.assertIn("공용 용어를 `GLOSSARY.md`에 남깁니다", korean)
        for text in (english, korean):
            self.assertIn("/plugin marketplace add robfold/one-word-one-thing", text)
            self.assertIn("/plugin install one-word-one-thing@one-word-one-thing", text)
            self.assertIn("npx skills add robfold/one-word-one-thing", text)
            self.assertIn("https://github.com/robfold/one-word-one-thing.git", text)
            self.assertIn("SKILL.ko.md", text)
            for skill in ("skills/poke-holes", "skills/term-keeper", "skills/poke-holes-with-terms"):
                self.assertIn(skill, text)
        self.assertIn("$poke-holes", english)

    def test_readmes_name_the_former_repo(self):
        self.assertIn("Formerly `shared-language`.", read(README))
        self.assertIn("예전 이름은 `shared-language`입니다.", read(README_KO))

    def test_old_names_are_not_used_as_names(self):
        old = ("grill-plan", "domain-glossary", "grill-with-glossary", "shared-language",
               "deep-modules", "architecture-survey", "bug-diagnosis", "diagnose-bug",
               "pr-body", "write-pr", "decision-questionnaire", "to-questionnaire")
        patterns = [p for o in old for p in ("$" + o, "skills/" + o, "robfold/" + o, "name: " + o)]
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts or "tests" in path.parts or path.suffix == ".pyc":
                continue
            text = path.read_text(encoding="utf-8")
            for pattern in patterns:
                self.assertNotIn(pattern, text, f"{path}: {pattern}")

    def test_sources_are_attributed(self):
        for text in (read(README), read(README_KO)):
            for phrase in ("mattpocock/skills", "Matt Pocock", "Eric Evans", "Domain-Driven Design", "The Hard Parts", "Khononov"):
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
