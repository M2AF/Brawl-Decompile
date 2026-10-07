# Address and relocation workflow

Use decomp-toolkit and the actual loader implementations as format authorities:
https://github.com/encounter/decomp-toolkit
https://github.com/Cuyler36/Ghidra-GameCube-Loader

## DOL conversion

For a valid initialized section containing runtime address A:

`file_offset = section_file_offset + (A - section_load_address)`

Check that the address is in exactly one valid section, and that the resulting byte range lies in the file. BSS has no serialized backing bytes. A header-derived address is not proof the image is unmodified or loaded as expected.

## REL conversion

Use section index S and offset O. For a serialized section:

`file_offset = section_file_offset[S] + O`

For an observed runtime base B[S]:

`runtime_address = B[S] + O`

Require O within the section. Reject absent/empty sections and out-of-range indices. For BSS, report a valid memory-relative location without a file offset. Module ID plus section offset remains useful when runtime bases differ between sessions.

## Imports and streams

An import entry identifies a target module and relocation-stream file offset. It does not itself describe the target function or patch destination. Resolve its stream using a tested parser that understands section-selection, offset accumulation, relocation types, and stream-end records. Preserve branch/instruction patch semantics and special main-executable conventions. A syntactically present stream can still contain invalid records; the bundled header helper does not check them.

When static imports remain unresolved, report the exact target module and cursor evidence. For a synthetic merged image, record section placement and analysis-to-runtime mapping rather than treating its virtual addresses as original.

## Triage limitations

The helper validates basic serialized section/import bounds and prints deterministic JSON. It deliberately leaves prolog/epilog decoding, relocation application, symbol resolution, file authentication, and runtime module placement to existing tested tools. Confirm any malformed input with the format parser; never repair the original in place.
