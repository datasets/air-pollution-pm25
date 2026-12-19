China's fine particle air pollution halved in a decade, from 63 micrograms per cubic metre in 2013 to 32 in 2023. That is still six times the World Health Organization's guideline of 5, and only five of the 227 countries and territories WHO covers had an estimated average within the guideline in 2023: Finland, Sweden, Greenland, Brunei and Tokelau. The world average fell from 34 in 2010 to 26 in 2023. This dataset gives WHO's estimate of the annual average PM2.5 concentration people breathe, weighted by where they live, for those 227 countries and territories from 2010 to 2023, with its uncertainty range, split by urban and rural areas, and averages for WHO regions, World Bank income groups and the world.

## What stands out

- **India and Pakistan cut theirs by a quarter or more but remain among the most polluted**: India from 58 in 2013 to 42 in 2023, Pakistan from 61 to 43.
- **The most polluted country in 2023 was Qatar** at 58, followed by Nigeria, Egypt and Cameroon.
- **North America went the other way in 2023**: the year of Canada's record wildfires, Canada rose from 7 in 2022 to 9 and the United States from 8 to 10.

## Data

- `data/pm25-by-country.csv`: one row per country and year, 2010 to 2023: the annual average PM2.5 concentration with the lower and upper bounds of WHO's estimate, and the country's WHO region.
- `data/pm25-by-area.csv`: the same by type of area: urban and rural, and within urban areas, cities and towns. Not every country has every type (218 have urban and rural figures, 185 have cities).
- `data/pm25-regions.csv`: averages for the six WHO regions, World Bank income groups and the world.

PM2.5 is particles 2.5 micrometres across or smaller, which reach deep into the lungs and can enter the bloodstream. The figures are modelled: WHO combines ground monitors with satellite readings and chemical transport models, so places with little monitoring have wider ranges. Urban and rural follow the UN's Degree of Urbanisation (urban means cities plus towns), not national definitions, so a country can count as mostly urban here. WHO's guideline since 2021 is an annual average of 5; its four interim targets run from 35 down to 10.

## Source and licence

World Health Organization, [Global Health Observatory](https://www.who.int/data/gho) API, indicator SDGPM25, [Concentrations of fine particulate matter (PM2.5)](https://www.who.int/data/gho/data/indicators/indicator-details/GHO/concentrations-of-fine-particulate-matter-(pm2-5)), SDG indicator 11.6.2 (as published in the GHO in May 2026, retrieved 19 December 2026). WHO provides data in accordance with its [data policy](https://www.who.int/about/policies/publishing/data-policy) and their use is subject to its [terms and conditions](https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions), which grant a licence to use, reproduce and extract the data for public health purposes with attribution, and forbid sale and commercial promotion. These are statistics of facts, and we label the package CC-BY-4.0 so attribution travels with it; WHO's terms take precedence. Please credit the World Health Organization.

## Upkeep

Updated annually at most: WHO publishes new estimates every two to three years. A GitHub Actions job checks monthly, rebuilds the files with `python3 scripts/build.py`, runs a data check (no empty, much smaller or reshaped files) and commits to the main branch if it passes. The figures quoted above are from the data published in May 2026.
