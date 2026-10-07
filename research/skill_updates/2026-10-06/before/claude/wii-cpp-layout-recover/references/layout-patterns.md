# C++ layout evidence patterns

Use the project's target compiler ABI and headers as the authority. Compare CodeWarrior symbol interpretation through the established tooling:
https://github.com/encounter/decomp-toolkit
https://github.com/matt-kempster/m2c

## Maintain separate confidence levels

- Observed: instruction accesses a specific width at a specific offset from a traced base.
- Constrained: allocation/stride or consistent use bounds a layout or type.
- Hypothesized: a semantic field name, base class, enum meaning or ownership relationship.
- Verified for this candidate: target compilation and binary comparison agree for the affected paths.

Never promote a semantic hypothesis merely because a layout matches in one unit.

## Worked partial example

Suppose a caller requests 0x30 bytes, passes the returned pointer to a constructor, and that constructor stores a table pointer at offset 0 and zeros a word at 0x10. This supports a 0x30 allocation instance, a possible vptr at 0, and a word initialized at 0x10. It does not establish the full class definition, that all instances have this allocation size, the word's declared type, or that every table entry is a virtual function.

Trace indirect calls through the stored table and corroborate with relocations and method/thunk bodies. Validate the table's metadata/slot arrangement before assigning method numbers. For a candidate adjusted `this`, carry the offset through accesses instead of assigning its fields to the complete object.

## Suggested table

| Offset/slot | Width | Observation | Candidate interpretation | Confidence | Next check |
|---|---|---|---|---|---|
| 0x10 | 4 | Constructor writes zero | Unknown word | Observed access | Examine readers |

Keep unknown regions explicit. Verify size/alignment with the target compiler; a host `sizeof` check is not a Wii ABI check. Distinguish a runtime observation from a static initialization and track object lifetime when interpreting vptr stores.
