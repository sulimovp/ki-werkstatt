"""Repository-weite Invarianten fuer KI-Werkstatt."""

from __future__ import annotations

import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

STUDENT_HTML_PAGES = [
    ROOT / "lektion" / "folien.html",
    ROOT / "demos" / "attention" / "index.html",
    ROOT / "demos" / "prototyp-schach" / "stufe1" / "index.html",
    ROOT / "demos" / "prototyp-schach" / "stufe2" / "templates" / "index.html",
]

# Pre-existing companion data scripts allowed on pages that degrade cleanly when opened alone.
ALLOWED_LOCAL_DATA_SCRIPTS = {
    "demos/attention/index.html": {"real_attention_data.js"},
    "demos/prototyp-schach/stufe1/index.html": {"puzzles_data.js"},
}


def parse_fen_board(fen: str) -> dict[str, str]:
    files = "abcdefgh"
    board: dict[str, str] = {}
    rows = fen.split()[0].split("/")
    assert len(rows) == 8
    for r_idx, row in enumerate(rows):
        rank = 8 - r_idx
        c = 0
        for ch in row:
            if ch.isdigit():
                c += int(ch)
            else:
                board[f"{files[c]}{rank}"] = ch
                c += 1
        assert c == 8, f"FEN row {row!r} does not have 8 columns"
    return board


def is_geometrically_legal_piece_move(piece: str, src: str, dst: str) -> bool:
    df = ord(dst[0]) - ord(src[0])
    dr = int(dst[1]) - int(src[1])
    adf, adr = abs(df), abs(dr)
    p = piece.lower()
    if p == "n":
        return (adf, adr) in ((1, 2), (2, 1))
    if p == "r":
        return (df == 0) != (dr == 0)
    if p == "b":
        return adf == adr and adf > 0
    if p == "q":
        return ((df == 0) != (dr == 0)) or (adf == adr and adf > 0)
    if p == "k":
        return max(adf, adr) == 1
    if p == "p":
        return adf <= 1 and adr in (1, 2)
    return False


def test_vorlage_skills_identical_and_complete():
    claude_dir = ROOT / "vorlage" / ".claude" / "skills"
    cursor_dir = ROOT / "vorlage" / ".cursor" / "skills"
    claude_files = sorted(p.relative_to(claude_dir) for p in claude_dir.rglob("*") if p.is_file())
    cursor_files = sorted(p.relative_to(cursor_dir) for p in cursor_dir.rglob("*") if p.is_file())
    assert claude_files == cursor_files
    assert len(claude_files) == 6

    for rel in claude_files:
        c_bytes = (claude_dir / rel).read_bytes()
        u_bytes = (cursor_dir / rel).read_bytes()
        assert c_bytes == u_bytes, f"Skill mismatch: {rel}"
        text = c_bytes.decode("utf-8").replace("\r\n", "\n")
        assert text.startswith("---\n")
        assert "description:" in text
        assert "## Fertig, wenn" in text


def test_vorlage_agents_lists_all_skills():
    skills_dir = ROOT / "vorlage" / ".claude" / "skills"
    skill_names = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
    assert len(skill_names) == 6
    agents_text = (ROOT / "vorlage" / "AGENTS.md").read_text(encoding="utf-8")
    for name in skill_names:
        assert name in agents_text, f"Skill {name!r} missing from vorlage/AGENTS.md"


def test_agents_md_concise():
    for rel in ("AGENTS.md", "vorlage/AGENTS.md"):
        lines = (ROOT / rel).read_text(encoding="utf-8").splitlines()
        assert len(lines) < 120, f"{rel} has {len(lines)} lines (>= 120)"
    regeln = (ROOT / "global" / "REGELN.md").read_text(encoding="utf-8")
    assert "## Modell-Routen" in regeln and "[Boss]" in regeln and "[Arbeiter]" in regeln
    assert regeln.startswith("<!-- ki-werkstatt start -->") and regeln.rstrip().endswith("<!-- ki-werkstatt end -->")
    assert len(regeln.splitlines()) < 120
    einrichten = (ROOT / "EINRICHTEN.md").read_text(encoding="utf-8")
    assert "global/REGELN.md" in einrichten and "vorlage/.claude/skills/" in einrichten


def test_zweite_familie_skill_concise():
    skill = ROOT / "vorlage" / ".claude" / "skills" / "zweite-familie-pruefen" / "SKILL.md"
    lines = skill.read_text(encoding="utf-8").splitlines()
    assert len(lines) <= 90, f"{skill} has {len(lines)} lines (> 90)"


def test_chess_puzzles_valid_and_synced():
    p_json = ROOT / "demos" / "prototyp-schach" / "stufe1" / "puzzles.json"
    p_js = ROOT / "demos" / "prototyp-schach" / "stufe1" / "puzzles_data.js"
    puzzles = json.loads(p_json.read_text(encoding="utf-8"))
    assert len(puzzles) >= 8

    for pz in puzzles:
        board = parse_fen_board(pz["fen"])
        src, dst = pz["solution"][:2], pz["solution"][2:4]
        assert src in board, f"{pz['id']}: no piece at {src}"
        piece = board[src]
        if pz["side_to_move"] == "w":
            assert piece.isupper(), f"{pz['id']}: expected white piece at {src}, got {piece}"
        else:
            assert piece.islower(), f"{pz['id']}: expected black piece at {src}, got {piece}"
        assert is_geometrically_legal_piece_move(piece, src, dst), f"{pz['id']}: illegal {piece} {src}->{dst}"

    # Verify JS mirror contains the exact same puzzle array
    js_text = p_js.read_text(encoding="utf-8")
    m = re.search(r"window\.CHESS_PUZZLES\s*=\s*(\[.*\]);", js_text, re.S)
    assert m is not None
    assert json.loads(m.group(1)) == puzzles


def test_real_attention_json_valid_and_monotonic():
    att_json = ROOT / "demos" / "attention" / "real_attention.json"
    data = json.loads(att_json.read_text(encoding="utf-8"))
    assert data["completed_count"] == 5
    assert "124M Parameter" in data["model_note"]
    assert data.get("param_count_m") is not None
    by_id = {sc["id"]: sc for sc in data["scenarios"]}
    for sc in data["scenarios"]:
        total_w = sum(sc["last_token_weights"])
        assert abs(total_w - 1.0) < 1e-3, f"{sc['id']} sum={total_w}"

    # Rule weight shrinks monotonically as unrelated ballast grows
    weights = [by_id[f"ballast_{i}"]["weight_rule"] for i in range(4)]
    assert weights[0] > weights[1] > weights[2] > weights[3], f"Unexpected weights: {weights}"


def test_swiss_german_and_no_em_dashes_in_deliverables():
    targets = [
        ROOT / "README.md",
        ROOT / "AGENTS.md",
        ROOT / "CLAUDE.md",
        ROOT / "modelle.md",
        ROOT / "ideen.md",
        ROOT / "quellen.md",
        ROOT / "lektion" / "ablauf_dozent.md",
        ROOT / "lektion" / "folien.html",
        ROOT / "demos" / "attention" / "index.html",
        ROOT / "demos" / "prototyp-schach" / "stufe1" / "index.html",
        ROOT / "demos" / "prototyp-schach" / "stufe2" / "templates" / "index.html",
        ROOT / "demos" / "prototyp-schach" / "stufe2" / "ARCHITEKTUR.md",
        ROOT / "vorlage" / "AGENTS.md",
        ROOT / "EINRICHTEN.md",
        ROOT / "global" / "REGELN.md",
        ROOT / "vorlage" / ".claude" / "skills" / "zweite-familie-pruefen" / "SKILL.md",
        ROOT / "vorlage" / ".cursor" / "skills" / "zweite-familie-pruefen" / "SKILL.md",
    ]
    for path in targets:
        text = path.read_text(encoding="utf-8")
        assert "—" not in text, f"Em dash found in {path}"
        cleaned = re.sub(r"`[^`]+`", "", text)
        cleaned = cleaned.replace("«ß»", "")
        assert "ß" not in cleaned, f"Sharp s found in prose of {path}"
        assert "C:/Users/" not in text and "C:\\Users\\" not in text, f"Local user path in {path}"
        assert "tripster-bot" not in text, f"Internal repo slug in {path}"


class _StudentHtmlParser(HTMLParser):
    """Course HTML rule parser (L1, L2, B1, B2, B3, B4), copied from PROG1 check_student_html."""

    HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[str, str, int]] = []
        self.ids: set[str] = set()
        self.html_attrs: dict[str, str | None] = {}
        self.show = {"de": 0, "en": 0}
        self.stack: list[str] = []
        self.nested: list[int] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        line = self.getpos()[0]
        if tag == "html":
            self.html_attrs = attr_map
        if attr_map.get("id"):
            self.ids.add(attr_map["id"] or "")
        if tag == "a" and attr_map.get("name"):
            self.ids.add(attr_map["name"] or "")
        for key in ("href", "src"):
            if key in attr_map and attr_map[key] is not None:
                self.links.append((key, (attr_map[key] or "").strip(), line))
        loc = attr_map.get("data-locale-show")
        if loc in self.show:
            self.show[loc] += 1
        if tag in self.HEADINGS:
            if any(t in self.HEADINGS for t in self.stack):
                self.nested.append(line)
            self.stack.append(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag in self.HEADINGS and tag in self.stack:
            while self.stack:
                if self.stack.pop() == tag:
                    break


def _check_course_html_rules(path: Path) -> list[str]:
    ok_prefix = ("#", "https://", "mailto:", "data:")
    rel = path.relative_to(ROOT).as_posix()
    allowed_scripts = ALLOWED_LOCAL_DATA_SCRIPTS.get(rel, set())
    text = path.read_text(encoding="utf-8")
    parser = _StudentHtmlParser()
    parser.feed(text)

    problems: list[str] = []
    for key, val, line in parser.links:
        if key == "src" and val in allowed_scripts:
            continue
        if val.startswith("//") or not val.startswith(ok_prefix):
            if val.startswith("http://"):
                problems.append(f"L1 line {line}: {key} uses http://: {val}")
            elif val == "":
                problems.append(f"L1 line {line}: empty {key}")
            else:
                problems.append(f"L1 line {line}: {key} points to a local path: {val}")
        elif val.startswith("https://") and "fonts.googleapis.com" in val:
            problems.append(f"L1 line {line}: external font CDN disallowed offline: {val}")
        elif val.startswith("#") and len(val) > 1 and val[1:] not in parser.ids:
            problems.append(f"L2 line {line}: anchor {val} has no matching id")

    if "data-locale" not in parser.html_attrs:
        problems.append("B1 <html> has no data-locale attribute")
    for btn_id in ("btn-de", "btn-en", "btn-light", "btn-dark"):
        if f'id="{btn_id}"' not in text:
            problems.append(f"B1 missing toggle #{btn_id}")
    if parser.show["de"] == 0 or parser.show["en"] == 0:
        problems.append(f"B2 missing bilingual blocks (de={parser.show['de']} en={parser.show['en']})")
    elif parser.show["de"] != parser.show["en"]:
        problems.append(f"B2 unequal data-locale-show blocks: de={parser.show['de']} en={parser.show['en']}")
    if "\u00df" in text:
        problems.append(f"B3 {text.count(chr(0xDF))} sharp s found (use ss)")
    for line in parser.nested[:5]:
        problems.append(f"B4 line {line}: heading inside a heading")
    return problems


def test_student_html_course_rules():
    failures: list[str] = []
    for path in STUDENT_HTML_PAGES:
        problems = _check_course_html_rules(path)
        for prob in problems:
            failures.append(f"{path.relative_to(ROOT).as_posix()}: {prob}")
    assert not failures, "Course HTML rule failures:\n" + "\n".join(failures)


def test_student_scripts_no_local_paths_and_fallbacks_present():
    att_py = (ROOT / "demos" / "attention" / "compute_real_attention.py").read_text(encoding="utf-8")
    assert "C:/Users/" not in att_py and "ai-stack" not in att_py
    for rel in (
        "demos/arduino-reaktionsspiel/compile.log",
        "demos/arduino-reaktionsspiel/fallback_2spieler/compile.log",
        "lektion/fallback/schach_stufe1_light.png",
        "lektion/fallback/attention_light.png",
        "lektion/fallback/attention_dark.png",
    ):
        assert (ROOT / rel).exists(), f"Missing deliverable/fallback: {rel}"
