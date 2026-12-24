# Request to save in Quarterback Cadence before coding (second stack: Python)

Save this with **New request** in Cadence and **approve version 1** before any code for the
change exists.

## Title

Add safety stock without changing unit rounding

## Repository

`<owner>/stock-py-demo` (the public demo repo, once the owner publishes it; not published yet)

## Description (the original request)

Reorders must also cover a safety stock of extra days of demand (default 2 days), on top of
the supplier lead time. The reorder report must show the safety stock units as their own
line. Rounding must keep working exactly as it does today: a partial unit is always rounded
up to a whole unit.

## Acceptance criteria

- **C1** The reorder quantity covers lead time plus `safety_days` (default 2) days of demand, minus stock on hand, never below zero.
- **C2** Partial units always round up to a whole unit (unchanged behaviour; for example 2.5 units a day for 5 days needs 13 units).
- **C3** The reorder report shows safety stock as its own `safety_units` field.
- **C4** Existing tests keep running; none are skipped or removed.

## Exclusions

- No change to `format_units`.
