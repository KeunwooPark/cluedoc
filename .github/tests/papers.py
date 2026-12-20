# The split rule and the prose rules of SKILL.md, as numbers a machine can
# check. An agent that updates one section at a time never sees a paper grow
# too big, so the limits are enforced here instead of trusted. Driven by
# run.sh against the example papers; also runs on any repo's .cluedoc/:
#
#   python3 .github/tests/papers.py path/to/.cluedoc [more/.cluedoc ...]
#
# Keep MAX_WORDS and MAX_SUBSECTIONS in step with "When to split" in SKILL.md.
import re, sys, pathlib

MAX_WORDS = 1500        # prose words, excluding frontmatter and visuals
MAX_SUBSECTIONS = 5     # `###` headings

FENCE = re.compile(r'^(```|~~~).*?^\1[ \t]*$', re.M | re.S)
FRONTMATTER = re.compile(r'\A---\n.*?\n---\n', re.S)
LINK_TARGET = re.compile(r'\]\([^)]*\)')
ISSUE_REF = re.compile(r'(?<![\w/&#])#\d+\b')


def prose(text):
    text = FRONTMATTER.sub('', text)
    return FENCE.sub('', text)


def check(path, rel):
    body = prose(path.read_text())
    bad = []
    words = len(LINK_TARGET.sub(']', body).split())
    if words > MAX_WORDS:
        bad.append(f"{rel}: {words} words of prose (limit {MAX_WORDS}): split it into child papers")
    subs = len(re.findall(r'^### ', body, re.M))
    if subs > MAX_SUBSECTIONS:
        bad.append(f"{rel}: {subs} sub-sections (limit {MAX_SUBSECTIONS}): split it into child papers")
    for line in body.splitlines():
        code = re.findall(r'`[^`\n]+`', line)
        if code:
            bad.append(f"{rel}: code in the prose: {', '.join(code[:3])}")
        refs = ISSUE_REF.findall(line)
        if refs:
            bad.append(f"{rel}: history in the prose: {', '.join(refs[:3])}")
    return bad


def main(roots):
    bad, count = [], 0
    for root in map(pathlib.Path, roots):
        for path in sorted(root.rglob('README.md')):
            count += 1
            bad += check(path, path.relative_to(root.parent))
    print("\n".join(bad) if bad else f"all {count} papers within the split and prose rules")
    return 1 if bad else 0


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit("usage: papers.py <.cluedoc dir> [...]")
    sys.exit(main(sys.argv[1:]))
