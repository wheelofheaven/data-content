"""Run with python -m unittest discover -s scripts from the content repository."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import validate


class PublishedLinks(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        override = patch.object(validate, "CONTENT_ROOT", self.root)
        override.start()
        self.addCleanup(override.stop)

    def page(self, path, fields="", body=""):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(f'+++\ntitle = "Example"\n{fields}\n+++\n{body}\n', encoding="utf-8")
        return file

    def links(self):
        errors = []
        validate.validate_links(errors)
        return [error.message for error in errors]

    def test_browser_paths_and_translated_sections(self):
        file = self.page("he/wiki/old.md", 'slug = "term"', """
[Another entry](../other/) and [the index](../).
[Topic](../../timeline/age/?via=wiki#sources)
[Source](/sources/witness/) [Alias](/start-here/)
[Lookup](/he/ref/?r=GEN-WOH-1:26) [Passage](/ref/GEN-WOH-1:26)
""")
        self.page("he/wiki/other.md")
        self.page("he/wiki/_index.md")
        self.page("he/timeline/age/index.md")
        self.page("sources/_generated/book.md", 'path = "/sources/witness/"')
        self.page("read/_index.md", 'aliases = [\n "/start-here/",\n]')
        self.page("he/ref.md")
        self.page("ref.md")
        self.assertEqual(self.links(), [])
        self.assertTrue(validate.is_translation(file))
        self.assertEqual(validate.get_section(file), "wiki")

    def test_only_published_routes_match(self):
        self.page("wiki/old.md", 'slug = "new"')
        self.page("draft.md", "draft = true")
        self.page("hidden/_index.md", "render = false")
        self.page("_index.md", body="""
[Filename](/wiki/old/) [Draft](/draft/#note) [Private](/hidden/)
[Case](/Wiki/new/) [Query](/missing/?r=GEN-WOH-1:26)
[No lookup page](/ref/GEN-WOH-1:26) [Valid](/wiki/new/)
""")
        errors = self.links()
        self.assertEqual(len(errors), 6, errors)
        for path in ["/wiki/old/", "/draft/", "/hidden/", "/Wiki/new/", "/missing/", "/ref/"]:
            self.assertTrue(any(path in error for error in errors), path)

    def test_bad_toml_fails_without_losing_the_other_checks(self):
        self.page("invalid.md", 'slug = "unclosed')
        self.page("a.md", body="[Missing](../b/)")
        errors = []
        validate.validate_frontmatter(errors)
        validate.validate_links(errors)
        self.assertEqual(sum("Invalid TOML" in e.message for e in errors), 1)
        self.assertTrue(any("/b/" in e.message for e in errors))
