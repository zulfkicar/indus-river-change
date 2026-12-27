# Satellite-Based Analysis of Surface Water Change Along the Indus River, 1990–2021

A satellite image can show less water simply because part of the river is missing from the image. I compared four stretches of the Indus to see where changes in water area were still clear after accounting for those gaps.

I used [monthly satellite maps](https://global-surface-water.appspot.com/download) from 1990 to 2021. I compared February with February and October with October to avoid mixing seasons.

## Comparing the same ground

I studied Jinnah, Chashma, Dera Ismail Khan and Taunsa. The first and last years with at least 95% coverage at all four sites in both months were 2000 and 2019. I measured where water appeared or disappeared between those years, then checked how much the missing areas could change the result.

![The same Chashma area in February 2000 and 2019, with gains, losses and missing observations shown separately.](chashma.svg)

The [water maps](https://developers.google.com/earth-engine/datasets/catalog/JRC_GSW1_4_MonthlyHistory) distinguish dry land from places the satellite couldn’t see. In the third map, blue means water on both dates. I excluded grey cells from the comparison and [weighted each row by its area](study.ipynb).

## Water loss at Chashma

Between February 2000 and February 2019, the area covered by water fell by **31.78 km²** where the satellite saw the same ground both times. Even if every missing spot was dry in 2000 and wet in 2019, the total loss would still be at least **27.53 km²**.

![Water gained and lost at four sites along the Indus](change.png)

At Taunsa in October, water appeared in some places and disappeared from others. In total, 40.69 km² changed between water and land, but the net gain was just 0.97 km². The map shows those changes better than the total does.

The study counts all surface water in each rectangle. It doesn’t measure river flow or explain what caused the changes.

[Compare the maps](https://zulfkicar.github.io/indus-river-change/) · [Read the notebook](study.ipynb) · [Source catalogue](sources.json) · [Rebuild the grids](rebuild.py)

Drag the divider to compare years. The blue water layer changes, while the background stays fixed at 2021. You can also open [map.html](map.html) offline.
