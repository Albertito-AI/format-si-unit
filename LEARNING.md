# What changes when a lower-case m becomes a capital M?

A spreadsheet exports two entries as `4.7m` and `4.7M`. A reader comparing
only the digits might report a perfect match. How large is the discrepancy,
and what information do we need before comparing them?

This lesson covers the [optional decimal comparison assistant](atlas_assist/README.md)
added to the Albertito-AI fork in [pull request 4](https://github.com/Albertito-AI/format-si-unit/pull/4).
It assumes both entries express the same underlying unit. Here, the final
letter supplies a prefix. The unit itself is understood from the column heading.

## Predict the result before running the example

Suppose the column records volts. The lower-case prefix means milli, so the
first entry represents 0.0047 volts. The capital means mega, so the second
represents 4,700,000 volts. The numeric parts are identical. The difference
between the prefix powers is `6 − (−3) = 9`. The candidate is a billion times
as large as the reference.

From a trusted checkout with Python 3.10 or later, run the built-in example
and its focused tests.

```sh
python3 -ISB atlas_assist/assist.py demo
python3 -ISB -m unittest discover -s atlas_assist -p 'check_domain.py'
```

Look for `equivalent: false` and a `prefix_power_difference` of 9.
The [comparison code](atlas_assist/domain.py) scales each numeric part
individually. A prefix difference alone cannot establish a ratio when the
numeric parts also differ.

## Try it

1. Compare `1000n` with `1u`. What is the candidate's prefix power minus
   the reference's power? Are the two quantities equal?
2. Two values are `1.2341m` and `1.2344m`. Would displaying each numeric
   part to three decimal places preserve the difference?
3. A colleague submits `10mm` as the candidate. Does the assistant establish
   that it differs from the reference?

## Answer key

1. The difference is `−6 − (−9) = 3`. Both quantities equal 0.000001 in the
   common unit. The [domain tests](atlas_assist/check_domain.py) also check
   both Unicode forms of the micro prefix.
2. Both would appear as `1.234m`. The originals differ by 0.0000003 in the
   common unit. Compare first and round for presentation afterwards.
3. No. The token contains two trailing letters. The checker returns
   `equivalent: null` and identifies the invalid field. Clarify the intended
   unit before removing anything.

This comparison preserves distinctions in the supplied decimal strings.
It cannot infer physical dimensions or measurement uncertainty, and it does
not simulate the upstream JavaScript implementation's numeric precision.
