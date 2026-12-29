# Satellite-Based Analysis of Surface Water Change Along the Indus River, 1990–2021

In October, the maps of Taunsa showed almost the same total area of water in 2000 and 2019. Looking at the two maps side by side, however, I could see large areas where water had appeared or disappeared. I wanted to measure both the change in area and the shift in where the water was.

[Compare the maps](https://zulfkicar.github.io/indus-river-change/) · [Open the notebook](study.ipynb)

Drag the divider across Taunsa to compare the October maps. The blue layer changes with the year. The background stays fixed at 2021.

I used [monthly satellite maps](https://global-surface-water.appspot.com/download) from 1990 to 2021. I compared February with February and October with October to avoid mixing seasons.

## Comparing the same ground

I studied Jinnah, Chashma, Dera Ismail Khan and Taunsa. A missing satellite observation can look like a loss of water if it is treated as dry land. I first checked how much ground was visible. The first and last years with at least 95% coverage at all four sites in both months were 2000 and 2019. I measured where water appeared or disappeared between those years, then checked how much the missing areas could change the result.

![The same Chashma area in February 2000 and 2019, with gains, losses and missing observations shown separately.](chashma.svg)

The [water maps](https://developers.google.com/earth-engine/datasets/catalog/JRC_GSW1_4_MonthlyHistory) distinguish dry land from places the satellite couldn’t see. In the third map, blue means water on both dates. I excluded grey cells from the comparison and [weighted each row by its area](study.ipynb).

## Separating water loss from missing observations

Between February 2000 and February 2019, the area covered by water fell by **31.78 km²** where the satellite saw the same ground both times. Even if every missing spot was dry in 2000 and wet in 2019, the total loss would still be at least **27.53 km²**.

![Water gained and lost at four sites along the Indus](change.png)

## A small net change can hide a large shift

At Taunsa in October, water appeared in some places and disappeared from others. In total, 40.69 km² changed between water and land, but the net gain was just 0.97 km². The map shows those changes better than the total does.

The study counts all surface water in each rectangle. It doesn’t measure river flow or explain what caused the changes.

[Source catalogue](sources.json) · [Rebuild the grids](rebuild.py) · [Open the offline map](map.html)
