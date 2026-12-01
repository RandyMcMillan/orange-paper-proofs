import unittest

from extract_formulas import extract, github_math, index_line, render


class FormulaFormattingTests(unittest.TestCase):
    def test_registry_index_body_and_sidecar(self):
        source = r"""## Scripts
**Formula** (**F_Check**):
$$script_sig_len > 0 && t_1 < M_{max}$$
The mask is $seq \mathbin{\&} 1$; compare `script_sig_len > 0`.
"""
        appendix = r"""# Sidecar
**Shared body**:
$$result \in \{\text{true}, \text{false}\}$$
"""
        doc = render(extract(source), appendix)
        tex = r"script\_sig\_len > 0 \&\& t_1 < M_{max}"
        self.assertIn(f"- **F_Check** (Scripts) — $`{tex}`$", doc)
        self.assertIn(f"**Formula** (**F_Check**):\n\n```math\n{tex}\n```\n\nThe mask", doc)
        self.assertIn(r"$`seq \mathbin{\&} 1`$; compare `script_sig_len > 0`", doc)
        self.assertIn("**Shared body**:\n\n```math\n"
                      r"result \in \{\text{true}, \text{false}\}" "\n```", doc)

    def test_truncation_does_not_send_partial_tex_to_mathjax(self):
        prefix = "x" * 64 + r"\text{"
        self.assertTrue(index_line("F", "P", f"$${prefix}abc}}$$").endswith(f"`{prefix} …`"))
        exact = "x" * 70
        self.assertTrue(index_line("F", "P", f"$${exact}$$").endswith(f"$`{exact}`$"))

    def test_inline_escapes_and_code_examples(self):
        source = r"""odd-$k$, $\text{min\_height}$ and `$x$`; already $`t_0`$.
~~~text
$$not math$$
~~~
"""
        expected = source.replace("$k$", "$`k`$").replace(
            r"$\text{min\_height}$", r"$`\text{min\_height}`$")
        self.assertEqual(github_math(source), expected)
