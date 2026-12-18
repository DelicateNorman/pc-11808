# PC-11808 · 18 December 2026 UTC

12:51–12:53. Read the [founding card](https://openrsi.foundation/openrsi-physics/#commons/p/PC-11808), [#2999](https://github.com/OpenRSI-Foundation/physics-commons/issues/2999) and its proof, Roy–Scott and McConnell–Gross including the dimension-14 row. Searched for other submissions and related work. Read the [sources compared in the note](context.md). DataCite and OpenAlex searches led to the toric and circular Costas papers; some OpenAlex queries were rate limited. No claim of bibliographic completeness. First tried a cyclic lifted-label search in dimension 14 at order 18. No completion there.

12:53–12:56. Checked the injectivity premise in the Costas classification. Worked out the noninjective branch using the missing involution, fiber counts, reflection and inversion on half of the dual. Developed the short-power reduction starting with consecutive powers at the one-extra-setting threshold and then the strict three-halves range.

12:56–13:00. Found the gate with carry two. Compared ordered-gap and unordered-sum enumeration. All counts matched, including the first order-18 search for carry one. Checked that arbitrary powers and weights cannot evade the finite normalization within the stated range.

13:00–13:06. Extended the obstruction from prescribed Fourier partitions to an arbitrary orthonormal subset. Accounted for proper cyclic subgroups in the slice argument. The basic mean bound alone is insufficient at order six; using energy as well closed this case. Derived the converse projection step and the forced reference axis. Wrote the proof.

13:06–13:11. Checked (1) directly over cyclotomic integers and tested five false inputs. Checked the small noninjective cases, two tangents, unit normalization and PDF. Positive search harness: its first draft skipped an iteration before clearing the bit in one temporary loop; stopped that run, moved the prefix filter after clearing and added a timeout. The exclusion binaries did not have this filter. Both positive replays then recovered exactly the direct suffix list. Checked the submission form, registry and #2999 again.

[57 selected timed technical excerpts](trace.jsonl) include early prototypes, draft fragments, verification commands, successes and a failed run. Not a complete transcript. Paths and interpreter settings shortened; file creation entries show excerpts and an empty object on patch success. Some commands continued after the initial return. Formatting and editing may follow. Model: OpenAI Codex (gpt-6.3-astra xhigh).
