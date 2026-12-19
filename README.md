Are executions in the United States rising again? This dataset lists every execution since the death penalty resumed in 1977, about 1,700 of them, with the state, date, method and the person's age, race and sex, and counts them by year, method and state, from the Death Penalty Information Center (DPIC). It is updated weekly.

## What stands out

- **Executions nearly doubled in 2025.** There were 47, up from 25 in 2024 and the most since 2009, and 42 in 2026 up to 10 December. The peak was 98 in 1999; the low since 1990 was 11 in 2021.
- **Florida drives the rise.** It carried out 19 of the 47 executions in 2025 and 22 of the 42 in 2026, after never more than 8 in a year before.
- **Old methods have returned.** In 2025, five executions used nitrogen gas and three the firing squad.
- **Texas dominates the long run.** It accounts for 605 of the 1,696 executions since 1977, more than a third; Florida (147) and Oklahoma (133) come next.

## Data

- `data/executions-by-year.csv`: executions each year since 1977, in total and by method.
- `data/executions-by-jurisdiction.csv`: executions since 1977 by state (and federal and military), with the first and latest year.
- `data/executions.csv`: every execution: date, name, race, sex and age of the person executed, the state, the county and region where the crime took place, method and protocol, years from sentence to execution, number of victims, and DPIC's flags for a white victim, foreign nationals, juveniles at the time of the crime and volunteers.

The current year is incomplete.

## Method and caveats

DPIC compiles the database from court records, state corrections departments and news reports. Race is as DPIC records it. The victim columns are reduced here to the number of victims and whether any was white; DPIC's detailed victim breakdown is not copied. Gas executions before 2024 used cyanide; since 2024 they use nitrogen.

## Source and licence

Death Penalty Information Center, [Execution Database](https://deathpenaltyinfo.org/executions/execution-database), CSV export, retrieved 19 December 2026 and archived in `archive/`. DPIC states no licence for the database (its site carries "©2026 Death Penalty Information Center"). Executions are public records; DataHub applies CC BY 4.0 to this compilation. Credit: Death Penalty Information Center, Execution Database.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) re-downloads DPIC's CSV every Monday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
