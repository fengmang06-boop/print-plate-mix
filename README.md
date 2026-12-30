# Print plate mix

How do you fill an order exactly if you have one-up, four-up and six-up slices of the same part? This small Python utility minimizes total production cost using whole plates. No packages or uploads.

```sh
python mix.py 14 1:190 4:465 6:630
```

Here the 4-up layout costs 465 cents **per plate** and the 6-up costs 630. Two sixes plus two singles cost 1,640 cents. Two fours plus a six cost **1,560 cents**. The largest plate first leaves an expensive tail.

Use positive integer cents and your own sliced layouts. Include all material once, including purge and supports. Use the same finished item across layouts. For every reachable quantity the algorithm tests each possible final plate, then reconstructs the cheapest mix. Ties favor fewer runs. No extras, geometry or multi-machine scheduling. This is production cost before fees and profit.

I also make [SpoolTiers](https://offline-tools.comet-mink-8698.chatgpt.site/spooltiers?utm_source=github). Try 14, 15 and 18 units in its free interactive example, which uses a separate cost model. The optional $7 offline tool imports sliced 3MF and text G-code statistics, compares cost with time and exports customer quotes. The script needs no purchase.
