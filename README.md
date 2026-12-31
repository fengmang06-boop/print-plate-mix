# Print plate mix

## Try it without Python

[Open the free calculator](https://offline-tools.comet-mink-8698.chatgpt.site/spooltiers/calculator?utm_source=github) or download [SpoolTiers-Free.html](SpoolTiers-Free.html) using **Download raw file** and open it locally in a modern browser. Enter the full cost and output of each of two repeatable plate layouts. Compare 14 pieces ($18.80) with 15 (no exact mix). This is production cost before markup. Use the Python script below for more layouts.

I maintain the calculator and the optional paid SpoolTiers desktop tool. Neither a payment nor an account is required for these examples. Your numbers stay on your device. The hosted page counts visits and button actions. The downloaded HTML runs offline.

## Run the script

### When the customer asks for 15 pieces

Run the example from the free HTML download with integer cents per plate.

```sh
python mix.py 15 4:550 6:780
```

Both layouts produce even quantities. No mix fills 15 pieces. Keep the order unchanged unless the customer approves a different quantity.

| Quantity | Whole plates | Production cost |
|---|---|---|
| 14 | two 4-up and one 6-up | $18.80 |
| 15 | impossible with these layouts | — |
| 16 | one 4-up and two 6-up | $21.10 |

To keep the order at 15, slice a single part and include its actual cost. Try `python mix.py 15 4:550 6:780 1:190`. The cheapest mix costs $20.70. The downloaded calculator and script show nearby feasible quantities within 1–10,000 when there is no exact solution. The script still exits with code 2 on an unfillable order and writes suggestions to stderr. Automated callers of `solve` still get `None`. All costs exclude profit and order-level fees.

### When the largest plate costs more overall

How do you fill an order exactly if you have one-up, four-up and six-up slices of the same part? This small Python utility minimizes total production cost using whole plates. No packages or uploads.

```sh
python mix.py 14 1:190 4:465 6:630
```

Here the 4-up layout costs 465 cents **per plate** and the 6-up costs 630. Two sixes plus two singles cost 1,640 cents. Two fours plus a six cost **1,560 cents**. The largest plate first leaves an expensive tail.

Use positive integer cents and your own sliced layouts. Include all material once, including purge and supports. Use the same finished item across layouts. For every reachable quantity the algorithm tests each possible final plate, then reconstructs the cheapest mix. Ties favor fewer runs. No extras, geometry or multi-machine scheduling. This is production cost before fees and profit.

I also make [SpoolTiers](https://offline-tools.comet-mink-8698.chatgpt.site/spooltiers?utm_source=github). Try 14, 15 and 18 units in its free interactive example, which uses a separate cost model. The optional $7 offline tool imports sliced 3MF and text G-code statistics, compares cost with time and exports customer quotes. The script needs no purchase.
