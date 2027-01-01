# Print plate mix

**Can you promise 15 parts?** In the [free calculator](https://offline-tools.comet-mink-8698.chatgpt.site/spooltiers/calculator?utm_source=github&utm_campaign=oddorder), try plates of 4 for $5.50 and 6 for $7.80. An order of 14 takes two small plates and one large plate ($18.80). Both sizes are even, so 15 is impossible with full plates. [Compare a single-part plate with keeping one spare](#print-a-spare-and-deliver-15) before quoting the customer.

## Try it without Python

[Open the free calculator](https://offline-tools.comet-mink-8698.chatgpt.site/spooltiers/calculator?utm_source=github) or download [SpoolTiers-Free.html](SpoolTiers-Free.html) using **Download raw file** and open it locally in a modern browser. Enter the full cost and output of each of two repeatable plate layouts. Compare 14 pieces ($18.80) with 15 (no exact mix). The first result is production cost. For an exact mix, enter your order costs and rates to check the selling price. Use the Python script below for more layouts.

I maintain the calculator and the optional paid SpoolTiers desktop tool. Neither a payment nor an account is required for these examples. Your numbers stay on your device. The hosted page counts visits and button actions. The downloaded HTML runs offline.

## Check a price before quoting

Start with the 14-piece example in the [free calculator](https://offline-tools.comet-mink-8698.chatgpt.site/spooltiers/calculator?utm_source=github). Choose **Find cheapest mix**, then **Calculate unit price**. The optional price check only appears when the two layouts can fill your order exactly.

Two four-part plates at $5.50 and one six-part plate at $7.80 cost $18.80. With another $4 for packing and setup, the order costs $22.80. A 9% fee and a 30% target margin leave 61% of revenue to cover that cost. They are example rates. Use your own rates and include each cost once.

| Step | Result |
|---|---:|
| Break-even unit price, rounded up | $1.79 |
| Unit price for the target margin, rounded up | $2.67 |
| 14 × $2.67 | $37.38 |
| Fee rounded once per order | $3.36 |
| Estimated profit before tax | $11.22 |

An extra cent matters. At $2.66 each the total would be $37.24. Allowing 61% for costs gives only $22.7164, below $22.80. The calculator uses the fee percentage before rounding to find the unit price. It rounds the fee to the nearest cent on the order for the displayed profit. Your marketplace may round differently. Taxes, minimum fees and tiered rates are outside this example.

## Customer quote

[Download the demo quote](Demo-quote.html) with **Download raw file**, then open it locally. This example comes from the optional $7 desktop tool using fictional two-tone key tags. It shows what a buyer sees without disclosing the seller's cost breakdown. Each quantity is a separate choice.

| Parts | Unit price | Total before tax |
|---:|---:|---:|
| 14 | $4.23 | $59.22 |
| 15 | $4.32 | $64.80 |
| 18 | $3.96 | $71.28 |
| 28 | $3.77 | $105.56 |

Why can this quote fill 15 pieces? The desktop example also has a one-part plate. Its 14-piece cost is about $36.10 after materials, machine time, labor, expected retries and order costs. The free example starts with two different plate costs and a $4 allowance. To check the pricing math alone, enter $17.30 instead of $4 so the estimated order cost is $36.10. With the same 9% fee and 30% margin you get $4.23 per part, or $59.22 total.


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

### Print a spare and deliver 15

What if a single plate costs $3.50 and the shop can keep at most one spare? Compare the same order twice.

```sh
python mix.py 15 4:550 6:780 1:350
python mix.py 15 4:550 6:780 1:350 --max-extra 1
```

| Allowed spares | Whole plates | Print | Deliver | Cost |
|---:|---|---:|---:|---:|
| 0 | two 4-up, one 6-up, one single | 15 | 15 | $22.30 |
| 1 | one 4-up, two 6-up | 16 | 15 | $21.10 |

Keeping the spare saves **$1.20** here. Divide the full $21.10 by the **15 delivered** to get $1.41 in production cost per sold part, rounded up. For a quote, use the unrounded order cost. Adding $4 for packing and setup, with a 9% fee and 30% margin, gives ($21.10 + $4) ÷ 0.61 ÷ 15. Round up to **$2.75 per part**, or **$41.25** before tax. The buyer pays for 15. The spare has no assumed resale value.

Try changing `1:350` to `1:190`. The exact mix wins at $20.70. If the job requires an exact count, omit the flag. The free HTML calculator uses exact quantities. The optional desktop tool can allow overproduction without a custom spare limit.

The script accepts orders and spare limits up to 10,000 each. It checks every output from the order through the permitted maximum, including both ends. It chooses the lowest total cost, then the fewest spares, then the fewest plates. If no mix qualifies, it returns exit code 2. Python callers can use `bounded_plan(15, [(4, 550), (6, 780)], 1)` to get `(16, 2110, [1, 2])` or `None` for an impossible job. Run `python -m unittest test_mix` to check the examples and compare with exhaustive search.

### When the largest plate costs more overall

How do you fill an order exactly if you have one-up, four-up and six-up slices of the same part? This small Python utility minimizes total production cost using whole plates. No packages or uploads.

```sh
python mix.py 14 1:190 4:465 6:630
```

Here the 4-up layout costs 465 cents **per plate** and the 6-up costs 630. Two sixes plus two singles cost 1,640 cents. Two fours plus a six cost **1,560 cents**. The largest plate first leaves an expensive tail.

Use positive integer cents and your own sliced layouts. Include all material once, including purge and supports. Use the same finished item across layouts. For every reachable quantity the algorithm tests each possible final plate, then reconstructs the cheapest mix. Ties at the same quantity favor fewer runs. Geometry and multi-machine scheduling are outside the model. This is production cost before fees and profit.

I also make [SpoolTiers](https://offline-tools.comet-mink-8698.chatgpt.site/spooltiers?utm_source=github). Try 14, 15 and 18 units in its free interactive example, which uses a separate cost model. The optional $7 offline tool imports sliced 3MF and text G-code statistics, compares cost with time and exports customer quotes. The script needs no purchase.
