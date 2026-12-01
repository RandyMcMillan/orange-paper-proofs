from html.parser import HTMLParser
import json
from pathlib import Path
import struct
import subprocess
import tempfile
import unittest

from extract_formulas import IMAGE_BASE, FormulaImages, extract, format_math, index_line, render, typeset_tex


class ImageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
        self.sources = []

    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.images.append(dict(attrs))
        elif tag == "source":
            self.sources.append(dict(attrs))


class FormulaFormattingTests(unittest.TestCase):
    def test_registry_index_body_and_sidecar(self):
        source = r"""## 5. Scripts
**Formula** (**F_Check**):
$$script_sig_len > 0 && t_1 < M_{max}$$
The mask is $seq \mathbin{\&} 1$; compare `script_sig_len > 0`.
"""
        appendix = r"""# Sidecar
**Shared body**:
$$result \in \{\text{true}, \text{false}\}$$
"""
        images = FormulaImages()
        template = render(extract(source), appendix, images)
        tex = r"script\_sig\_len > 0 \&\& t_1 < M_{max}"
        with tempfile.TemporaryDirectory() as tmp:
            doc = images.write(template, Path(tmp) / "FORMULAS.md")
            parser = ImageParser()
            parser.feed(doc)
            self.assertEqual([image["alt"] for image in parser.images],
                             [tex, tex, r"seq \mathbin{\&} 1",
                              r"result \in \{\text{true}, \text{false}\}"])
            for image, source in zip(parser.images, parser.sources, strict=True):
                self.assertEqual(source["media"], "(prefers-color-scheme: dark)")
                for src in (image["src"], source["srcset"]):
                    data = (Path(tmp) / src).read_bytes()
                    self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
                    self.assertEqual(struct.unpack(">II", data[16:24]),
                                     (int(image["width"]) * 3, int(image["height"]) * 3))
                self.assertLessEqual(int(image["width"]), 304)
            self.assertNotIn("$", doc)
            self.assertNotIn("```math", doc)
            self.assertNotIn("@@FORMULA:", doc)
            self.assertIn("- *5. Scripts*<br>\n  **F_Check**<br>\n  <picture>", doc)
            self.assertIn("**Formula** (**F_Check**):\n\n<picture>", doc)
            self.assertIn("; compare `script_sig_len > 0`.", doc)
            self.assertIn("**Shared body**:\n\n<picture>", doc)
            self.assertEqual(doc.splitlines()[2], "## Index of Formulas")
            self.assertEqual(doc.splitlines()[0], "# Formulas")
            appendix, footer = doc.split("\n## About this registry\n")
            self.assertIn("**Shared body**:", appendix)
            self.assertIn("**1 behavioral formulas**", footer)

    def test_inline_escapes_and_code_examples(self):
        source = r"""odd-$k$, $\text{min\_height}$ and `$x$`; already $`t_0`$.
~~~text
$$not math$$
~~~
"""
        calls = []

        def image(tex, display):
            calls.append((tex, display))
            return "[equation]"

        expected = source.replace("$k$", "[equation]").replace(
            r"$\text{min\_height}$", "[equation]").replace("$`t_0`$", "[equation]")
        self.assertEqual(format_math(source, image), expected)
        self.assertEqual(calls, [("k", False), (r"\text{min\_height}", False), ("t_0", False)])

    def test_code_typography_keeps_operators_literal_and_alt_text_unstyled(self):
        predicate = r"len>=1\&\&(prefix\_nonzero!=0||last!=128)"
        modulus = r"\forall byte: \text{SighashBase}(byte) = byte \% 32"
        self.assertEqual(typeset_tex(predicate),
                         r"\texttt{len~>=~1 \&\& (prefix\_nonzero~!=~0 || last~!=~128)}")
        self.assertEqual(typeset_tex(modulus),
                         r"\forall byte: \text{SighashBase}(byte) = byte \mathbin{\texttt{\%}} 32")
        for math in (r"50\%", r"byte \bmod 32", r"||x||", r"\text{a || b}",
                     r"t_1 < t_2 \&\& t_2 != 0"):
            self.assertEqual(typeset_tex(math), math)
        images = FormulaImages()
        template = images(predicate, False) + "\n" + images(modulus, True)
        with tempfile.TemporaryDirectory() as tmp:
            parser = ImageParser()
            parser.feed(images.write(template, Path(tmp) / "FORMULAS.md"))
            self.assertEqual([i["alt"] for i in parser.images], [predicate, modulus])

    def test_long_index_equations_wrap_without_truncating_tex(self):
        images = FormulaImages()
        tex = (r"\text{FindAndDelete}(script, \text{SerializePush}(sig)) == "
               r"\text{RemoveExactPush}(script, \text{SerializePush}(sig))")
        template = images(tex, True) + "\n" + index_line(
            "F_FindAndDelete", "Scripts", f"$${tex}$$", images)
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "FORMULAS.md"
            doc = images.write(template, output)
            assets = Path(tmp) / "formula-images"
            before = {file.name: file.read_bytes() for file in assets.iterdir()}
            stale = [assets / ("0" * 64 + suffix) for suffix in (".png", "-light.png", "-dark.png")]
            for file in stale:
                file.write_bytes(b"obsolete generated image")
            unrelated = assets / "unrelated.png"
            unrelated.write_bytes(b"do not delete")
            self.assertEqual(images.write(template, output), doc)
            self.assertFalse(any(file.exists() for file in stale))
            self.assertEqual(unrelated.read_bytes(), b"do not delete")
            for name, content in before.items():
                self.assertEqual((assets / name).read_bytes(), content)
            parser = ImageParser()
            parser.feed(doc)
            self.assertEqual([image["alt"] for image in parser.images], [tex, tex])
            self.assertNotIn(" …", doc)
            for image in parser.images:
                self.assertLessEqual(int(image["width"]), 304)
                self.assertGreater(int(image["height"]), 32)

    def test_invalid_tex_fails_instead_of_generating_an_error_image(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(
                ["node", str(Path(__file__).with_name("render_formula_images.mjs")), tmp],
                input=json.dumps([{"id": "bad", "tex": r"\notARealCommand", "display": True}]),
                text=True, capture_output=True,
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Undefined control sequence", result.stderr)
            self.assertEqual(list(Path(tmp).glob("*.png")), [])

    def test_text_mode_escapes_render_as_underscores(self):
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run(
                ["node", str(Path(__file__).with_name("render_formula_images.mjs")), tmp],
                input=json.dumps([
                    {"id": "text", "tex": r"\text{min\_height}", "display": True},
                    {"id": "math", "tex": r"\mathrm{min\_height}", "display": True},
                ]),
                text=True, capture_output=True, check=True,
            )
            print("\n==== \\text{min\\_height} must not show a literal backslash ====")
            self.assertEqual((Path(tmp) / "text-light.png").read_bytes(),
                             (Path(tmp) / "math-light.png").read_bytes())

    def test_cdn_links_keep_generated_assets_local(self):
        images = FormulaImages(IMAGE_BASE + "/")
        template = images("result == 0", True)
        with tempfile.TemporaryDirectory() as tmp:
            doc = images.write(template, Path(tmp) / "FORMULAS.md")
            parser = ImageParser()
            parser.feed(doc)
            assets = Path(tmp) / "formula-images"
            ink = {}
            masks = []
            for theme, url in (("light", parser.images[0]["src"]), ("dark", parser.sources[0]["srcset"])):
                asset, = assets.glob(f"*-{theme}.png")
                self.assertEqual(url, f"{IMAGE_BASE}/{asset.name}")
                rgba = subprocess.check_output(["node", "-e",
                    "require('sharp')(process.argv[1]).ensureAlpha().raw().toBuffer()"
                    ".then(data => process.stdout.write(data))", str(asset)])
                mask = rgba[3::4]
                self.assertEqual(mask[0], 0, "padding must be transparent")
                i = 4 * mask.index(255)
                self.assertEqual(len(set(rgba[i:i + 3])), 1, "ink must be neutral gray")
                ink[theme] = rgba[i]
                masks.append(mask)
            self.assertEqual(masks[0], masks[1], "switching themes must not change the glyphs")
            self.assertLess(ink["light"], ink["dark"])
