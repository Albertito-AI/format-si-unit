# SI unit companion · Reproducibility exercise

**A measurement changes from metres to millimetres. Did the uncertainty change?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/format-si-unit/tree/fe8f67f19c6221d30349ca7de112d4bc96a77a38). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Scale the value and its absolute uncertainty together. Convert back and compare before applying display rounding.

**Boundary of the conclusion**
Extra printed digits do not create additional precision.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/format-si-unit/blob/fe8f67f19c6221d30349ca7de112d4bc96a77a38/README.md)
- [format-mm.ts](https://github.com/Albertito-AI/format-si-unit/blob/fe8f67f19c6221d30349ca7de112d4bc96a77a38/format-mm.ts)
- [parse-si-unit.ts](https://github.com/Albertito-AI/format-si-unit/blob/fe8f67f19c6221d30349ca7de112d4bc96a77a38/parse-si-unit.ts)
- [index.ts](https://github.com/Albertito-AI/format-si-unit/blob/fe8f67f19c6221d30349ca7de112d4bc96a77a38/index.ts)
- [get-si-prefix-multiplier.ts](https://github.com/Albertito-AI/format-si-unit/blob/fe8f67f19c6221d30349ca7de112d4bc96a77a38/get-si-prefix-multiplier.ts)

## Compare the workflow

Compare the decision above with the upstream project at a recorded revision.

Use [tscircuit/format-si-unit (upstream)](https://github.com/tscircuit/format-si-unit) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correct decisions, number of manual lookups and time until the supporting record is found.
- **Scope** Compare the shared task only. A fork may add a companion that upstream does not supply.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
9dafeab1ebfdb29290385d75288e8d892898df86f8063c2dbfb90ab7091fddb9  README.md
0085c29ff57890938d672547f905b4098e06baf6116085ba4b0be6c82ce30266  format-mm.ts
29f65451a23deef884ea52c24a4e2047e67bbe544beded5cc67be84f6bf39e34  parse-si-unit.ts
0e46d5745ae770b30c2017bba84770696962ce1da5ab6d3a2bf1387e88e8a54e  index.ts
f8fd938e4e072a60d8f25b9de7e9b1417b4b3ae93e4b4c309d07c84c240bd733  get-si-prefix-multiplier.ts
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
