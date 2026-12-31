# Print plate mix

## Try it without Python

[Open the free calculator](https://offline-tools.comet-mink-8698.chatgpt.site/spooltiers/calculator?utm_source=github) or download [SpoolTiers-Free.html](SpoolTiers-Free.html) using **Download raw file** and open it locally in a modern browser. Enter the full cost and output of each of two repeatable plate layouts. Compare 14 pieces ($18.80) with 15 (no exact mix). This is production cost before markup. Use the Python script below for more layouts.

I maintain the calculator and the optional paid SpoolTiers desktop tool. Neither a payment nor an account is required for these examples. Your numbers stay on your device. The hosted page counts visits and button actions. The downloaded HTML runs offline.

## Run the script

How do you fill an order exactly if you have one-up, four-up and six-up slices of the same part? This small Python utility minimizes total production cost using whole plates. No packages or uploads.

```sh
python mix.py 14 1:190 4:465 6:630
```

Here the 4-up layout costs 465 cents **per plate** and the 6-up costs 630. Two sixes plus two singles cost 1,640 cents. Two fours plus a six cost **1,560 cents**. The largest plate first leaves an expensive tail.

Use positive integer cents and your own sliced layouts. Include all material once, including purge and supports. Use the same finished item across layouts. For every reachable quantity the algorithm tests each possible final plate, then reconstructs the cheapest mix. Ties favor fewer runs. No extras, geometry or multi-machine scheduling. This is production cost before fees and profit.

I also make [SpoolTiers](https://offline-tools.comet-mink-8698.chatgpt.site/spooltiers?utm_source=github). Try 14, 15 and 18 units in its free interactive example, which uses a separate cost model. The optional $7 offline tool imports sliced 3MF and text G-code statistics, compares cost with time and exports customer quotes. The script needs no purchase.
