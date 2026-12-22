# Could gaps in satellite coverage explain the Indus water loss at Chashma?

Open the [swipe map](map.html) at Chashma and compare February 2000 with February 2019. The blue area appears to shrink. But a blank patch on a satellite map can mean two very different things: the ground was dry, or the satellite never got a usable view of it.

I wanted to know **how much of the apparent loss could be explained by missing observations alone**. I compared February with February and October with October at four stretches of the Indus: Jinnah, Chashma, Dera Ismail Khan and Taunsa. The monthly maps cover 1990–2021.

First I counted water only where both maps had a reading. Then I gave every missing pixel the label most likely to overturn the result. If the direction of change survived that test, gaps in coverage alone couldn’t explain it.

## What survived the test at Chashma?

Between February 2000 and February 2019, the area classified as water near Chashma fell by **31.78 km²** on pixels observed both times. Even if every missing pixel was dry in 2000 and wet in 2019, the full area would still show a loss of at least **27.53 km²**.

That calculation assumes the recorded labels are correct. The study counts all surface water in each rectangular window, including water outside the river channel.

## Explore the map

Download the raw [map.html](map.html) file and open it offline in a recent browser. Drag the divider across Chashma, then switch to Taunsa. Blue marks water for the selected month. The satellite backdrop stays fixed at 2021. **Download** exports the water grids without the backdrop.

![Water gains and losses from 2000 to 2019 at four Indus reaches, February above October](change.png)

## Run the study

The [notebook](study.ipynb) covers February and October from 1990 to 2021. The first and last years with at least 95% coverage in both months at all four sites were 2000 and 2019.

From the repository directory, run:

```sh
python -m pip install numpy pandas matplotlib jupyterlab
jupyter lab study.ipynb
```

Run all cells offline to verify the 64 frame hashes in [sources.json](sources.json), regenerate the figure and compare trends. At Dera Ismail Khan, the February trend reverses when the analysis follows the same pixels across the same 17 years.

The [water labels](water.npz) are included. To rebuild them from the original tiles, install Rasterio and run [rebuild.py](rebuild.py) with `python rebuild.py path/to/tiles` (files named `YYYY_MM.tif`). Without a directory, the script requests the public tiles online. It replaces `water.npz` after checking all frame hashes.

## Sources and reuse

Source: EC JRC/Google. Cropped [Copernicus Global Surface Water Monthly History VER5-0](https://global-surface-water.appspot.com/download). Method: [Pekel et al., Nature 540, 418–422 (2016)](https://doi.org/10.1038/nature20584).

Backdrop: [2021 Sentinel-2 RGBNIR median composite](https://esa-worldcover.org/en/data-access) via [Terrascope](https://docs.terrascope.be/Developers/WebServices/OGC/MapProxy.html), cropped, resampled and compressed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). © ESA WorldCover project 2021 / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium.
