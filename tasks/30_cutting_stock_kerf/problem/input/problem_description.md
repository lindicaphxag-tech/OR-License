# Cutting Stock with Saw Kerf: Problem Description

## 1. Scope

A mill cuts ordered pieces from purchased bar stock. Each bar is cut into pieces; every cut removes blade width from the bar. Bars are drawn from stock lengths with limited availability, and each bar used costs its stock length's price.

## 2. Input

Each instance is a JSON object with `stock`, `kerf_mm` and `pieces`.

- `stock`: list of entries with `stock_id` (string), `length_mm` (positive number), `cost` (positive number, price of one bar of this stock), `available` (positive integer, bars on hand).
- `kerf_mm`: positive number, blade width consumed by each cut.
- `pieces`: list of entries with `piece_id` (string), `length_mm` (positive number), `demand` (positive integer).

Piece identifiers are unique within an instance; a bar may hold repeated pieces of the same identifier.

## 3. Output

One JSON object with a single field `bars`: a list of bars, each `{"stock_id": <id>, "pieces": [<piece_id>, ...]}`.

Every demanded piece must appear exactly `demand` times across all bars, and no other identifier may appear. The number of bars of each `stock_id` must not exceed its `available`.

## 4. Kerf and fit

A bar holding `n` pieces consumes `n - 1` cuts, so its used length is the sum of piece lengths plus `(n - 1) * kerf_mm`. That used length must not exceed the bar's `length_mm`. A bar with one piece consumes no cut. Empty bars are not allowed.

## 5. Score

The cost of a plan is the sum of `cost` over every bar used. Lower cost is better. Stock that is available but unused costs nothing.

## 6. Edge cases

A piece longer than any stock length makes the instance infeasible. A plan that meets demand but exceeds available stock is infeasible, not merely expensive.
