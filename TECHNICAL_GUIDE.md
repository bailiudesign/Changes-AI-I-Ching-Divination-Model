# Changes · Agent Skill — Technical Guide

**Three-number Plum Blossom Numerology Divination (PBND)** | Agent Skill package v0.1.0 preview

The original art project and AI model are named Changes v1.0, as described in [README.md](README.md). This technical guide refers to the version of the portable Agent Skill package, not the original model version.

Changes is a portable Agent Skill and a deterministic offline I Ching casting engine. It preserves the custom three-number protocol of the original project while adding traditional body/use relationships, nuclear and transformed hexagrams, and contextual symbolic guidance.

> Changes 是基于《周易》与梅花易数象数传统的 AI Skill。它根据用户自行提供的三组三位数起卦，以固定算法检索本卦、互卦、变卦，结合卦辞、动爻及体用关系进行传统象征解读。它不是经科学验证的预测工具。

## Quick start / 快速开始

Python 3.9+; no package installation or internet access required for casting.

```bash
python scripts/pbnd.py --question "Will my interview go well?" 221 321 987
python scripts/pbnd.py --lookup 1-5
python scripts/pbnd.py --validate-db
python -m unittest discover -s tests -v
```

The CLI returns JSON with a deterministic chart, not an AI-generated interpretation. To use in a compatible Agent Skills client, install/copy the entire `changes-pbnd` directory into the client's skills directory (the exact path depends on the client), then invoke Changes or ask an I Ching question. `SKILL.md` provides the agent's conversation and interpretation protocol. A system that only hosts files, such as a GitHub repository, does not itself run an AI conversation.

### Algorithm / 起卦算法

| Input | Remainder | Meaning |
|---|---|---|
| A | A % 8, 0 → 8 | 下卦 lower |
| B | B % 8, 0 → 8 | 上卦 upper |
| C | C % 6, 0 → 6 | 动爻 moving line |

Index = upper-lower. Use the exact database record and count lines bottom to top. Example `221 321 987` → `1-5` → 天风姤 (䷫), 九三动 → 互卦乾, 变卦天水讼.  This is the Changes-specific three-number method; some traditional methods instead use other number orders and sums.

### Repository structure / 文件结构

```text
changes-pbnd/
  SKILL.md
  README.md
  assets/
    hexagrams.json
    Yiching-database-CN-rebuilt.csv
  references/
    method.md
    interpretation.md
    sources.md
  scripts/
    pbnd.py
    import_classics.py
  tests/
    test_pbnd.py
  .github/workflows/tests.yml
  .gitignore
```

### Database / 数据库

64 unique Index entries, 384 line fields, legacy columns Sequence, Index, Name, Judgement, Image, Line-1…Line-6. `Image` is 大象辞 (text), while the engine creates the visual `Symbol` and six-line diagram. `TextStatus` records draft provenance; `ReferenceURL` provides a collation target. The dataset is newly reconstructed and NOT a recovered copy of the missing XLSX. The Chinese text is a provisional independent reconstruction of the ancient text, not a fully collated edition. Structural tests do not establish textual fidelity. Check classical quotations against a reputable edition before scholarly publication.

To import a compatible local ancient-text source after checking rights:

```bash
python scripts/import_classics.py path/to/classics.json imported-data
python scripts/pbnd.py --db imported-data/hexagrams.json --validate-db
python scripts/pbnd.py --db imported-data/hexagrams.json --question "Example" 221 321 987
```

The importer never automatically downloads data; it expects the `hexagrams` object keyed by `upper,lower` with the fields described in its docstring. See `references/sources.md` for possible sources and limitations. The CLI also accepts a legacy-compatible UTF-8 CSV with these fields; do not let spreadsheet software convert indices such as `1-5` to dates. Keep `Index` as text.

### GitHub publishing / 上传 GitHub

Create an empty repository called `changes-pbnd`. Open a terminal in the extracted `changes-pbnd` directory, then:

```bash
git init
git add .
git commit -m "Initial Changes PBND Agent Skill"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/changes-pbnd.git
git push -u origin main
```

Replace `YOUR-USERNAME` and sign in to GitHub as required. You can alternatively upload the contents of the folder through GitHub's web interface, keeping the directory structure. The included workflow runs tests on pushes and pull requests. The ZIP is a local release artifact, not a published repository.

### Sources, safety and licensing

See [source register](references/sources.md), including five user-provided PDFs and four links, and [method](references/method.md). The PDFs and modern translations/annotations are intentionally excluded. The project README specifies the MIT License; see [LICENSE](LICENSE). Check third-party rights before public distribution. The ancient Chinese classical text itself is public-domain material; editorial variants and other material may have separate rights.

Use Changes for cultural learning, reflective entertainment and traditional symbolic interpretation. It is not a substitute for medical, legal, financial or safety advice, nor evidence of future events, private mental states or missing persons/animals' locations.
