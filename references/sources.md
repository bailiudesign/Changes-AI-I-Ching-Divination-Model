# Source register / 资料来源与权利边界

## Original conversation and uploaded materials

The original Changes conversation is the authority for the three-digit input contract, A/B/C remainder rules and exact `upper-lower` index. The old XLSX could not be recovered. Its historical successful 1-5 retrieval confirms 姤 as sequence 44 and the `Judgement`, `Image` and six line fields. This release does not claim to be a byte-for-byte restoration.

| 用户提供的文件 | 实际使用情况 |
|---|---|
| 梅花易数：基础体系框架.pdf (30 pages) | Relevant extracted sections read: 先天卦数 (PDF pp. 1,4), 五行 (pp. 5–6), 直接以数起卦, 体用变卦, 出行占, 失物占. It describes a two-number method with a different order and moving-line formula; not substituted into Changes. |
| 梅花易数白话解.pdf | Scan; visually inspected PDF pp. 1,4,8,9: title/edition, trigram numbers, remainder methods, mutual trigrams and 乾坤 exception. No full OCR or full-text collation performed. |
| 梅花易数（宋）邵雍撰；陈阳整理.pdf | Scan; inspected title/introduction and TOC as supplied, including sections on 体用 and 失物. Not fully transcribed. |
| 1394526855279file.pdf | 《現代圖解梅花易數》 excerpt, 32 pages; title, contents and preface checked; not a complete six-four hexagram text source. |
| Wilhelm_R_The_I_Ching_or_Book_of_Changes_(abriged).pdf | Wilhelm/Baynes English translation excerpt; title/contents extraction has encoding defects. Reference only, not included or used as a source of copied English text. |

## User supplied links (access checked 2026-12-01)

- [《梅花易数》目录](https://chinesebooks.github.io/yijingshuji/meihuayishu/) and [卷一](https://chinesebooks.github.io/yijingshuji/meihuayishu/2777.html), [卷二](https://chinesebooks.github.io/yijingshuji/meihuayishu/2774.html): traditional material for comparison, including trigram order and remainder/体用 methods. Online chapter pages accessible.
- [Scribd 教程 950921055](https://www.scribd.com/document/950921055/梅花易数入门教程-3) and [Scribd 教程 720120965](https://www.scribd.com/document/720120965/梅花易数入门教程): accessible title, contents and visible text; appear to be similar beginner tutorials; both marked All Rights Reserved. Not republished, not treated as independent confirmation of predictive efficacy.
- [知乎文章](https://zhuanlan.zhihu.com/p/20227949946): returned HTTP 403; contents not verified or used.

## Additional verification resources

- [Agent Skills specification](https://agentskills.io/specification): portable SKILL.md metadata and directory conventions.
- [维基文库《周易》](https://zh.wikisource.org/zh-hans/周易): 64-hexagram reference table and public-domain ancient text links. The numeric matrix was checked against this table, transposed to the project convention (upper rows, lower columns). The local dataset includes per-hexagram reference URLs for further verification, not a claim that all pages were retrieved.
- [Possible public-domain-text source for collation](https://raw.githubusercontent.com/toastedqu/meihua/main/app/data/classics.json): web preview accessible, complete file download into the working environment failed. This source describes its ancient text as transcribed from Wikisource; verify the source and redistribution terms yourself before importing. An optional local importer is supplied; it imports only judgment, big image, six original lines, references and revision identifiers, not modern commentary. No source code from that project is included.

## Local database status

`assets/hexagrams.json` and its CSV mirror contain a reconstructed draft of the ancient Chinese judgment, big image and six lines for all 64 hexagrams. These were manually assembled from the familiar classical text and historical conversation excerpts; the exact edition, orthography, punctuation and each individual character have **not** been independently collated. All 64 indices, King Wen sequence values and line labels are structurally checked. The 1-5 record matches the old conversation excerpt apart from normalization. `TextStatus` discloses the draft status. `ReferenceURL` is a collation target. Do not call this a verified scholarly edition. A complete public-domain text import or manual comparison to an identified edition is recommended before a stable release.

The original Chinese classical works predate modern copyright. Modern translations, editorial annotations, textbook scans, website material and contemporary design/layout may have separate rights. The public repository intentionally excludes all five PDFs, copies of Scribd pages, and private conversation logs. No third-party modern translation is bundled. No code license has been selected by the project owner yet; select one before describing the code as open source.
