Are executions in the United States rising again? This dataset lists every execution since executions resumed in 1977, after the Supreme Court reinstated the death penalty in 1976, about 1,700 of them, with the state, date, method and the person's age, race and sex, and counts them by year, method and state, from the Death Penalty Information Center (DPIC). It is updated weekly.

## What stands out

- **Executions nearly doubled in 2025.** There were 47, up from 25 in 2024 and the most since 2009, and 42 in 2026 (to 10 December, as DPIC's year-end report also counts). The peak was 98 in 1999; the low since 1990 was 11 in 2021.
- **Florida drives the rise.** It carried out 19 of the 47 executions in 2025 and 22 of the 42 in 2026, after never more than 8 in any year from 1977 to 2024.
- **Lethal injection is no longer the only method.** It was used for every execution from 2021 to 2023. In 2024 Alabama began using nitrogen gas, a new method, for three executions. In 2025, five executions used nitrogen (four in Alabama, one in Louisiana) and three the firing squad (South Carolina), last used in 2010; in 2026 the US military carried out an execution by firing squad, its first execution in decades.
- **Texas dominates the long run.** It accounts for 605 of the 1,696 executions since 1977, more than a third; Florida (147) and Oklahoma (133) come next.

## Data

- `data/executions-by-year.csv`: executions each year since 1977, in total and by method.
- `data/executions-by-jurisdiction.csv`: executions since 1977 by state (and federal and military), with the first and latest year.
- `data/executions.csv`: every execution: date, name, race, sex and age of the person executed, the jurisdiction (and federal district or military branch), the state, county and region where the crime took place, method and protocol, sentence date and years from sentence to execution, number of victims, and DPIC's flags for a white victim, foreign nationals (with nationality), juveniles at the time of the crime, volunteers, military veterans and intellectual disability.

The current year is incomplete.

## Method and caveats

DPIC compiles the database from news reports, state departments of corrections and the NAACP Legal Defense Fund, with older county and victim data from Professor Frank Baumgartner (University of North Carolina). Federal and military executions are counted as their own jurisdictions, not under the state where they took place (federal executions are carried out in Terre Haute, Indiana). Victim information covers only the case for which the death sentence was carried out. Race is as DPIC records it. This copy leaves out DPIC's detailed breakdowns of victims by race and sex, its short victim summary, county FIPS codes and internal person IDs. The 11 gas executions before 2024 used cyanide gas chambers (historical context; DPIC leaves their protocol blank); since 2024 gas executions use nitrogen. Dates are local execution dates.

## Source and licence

Death Penalty Information Center, [Execution Database](https://deathpenaltyinfo.org/executions/execution-database), CSV export, retrieved 19 December 2026 and archived in `archive/`. DPIC states no licence for the database (its site carries "©2026 Death Penalty Information Center"). Executions are public records; DataHub applies CC BY 4.0 to this compilation. Credit: Death Penalty Information Center, Execution Database.

## Upkeep

Living, updated weekly. A GitHub Action (`.github/workflows/update.yml`) re-downloads DPIC's CSV every Monday (`scripts/fetch.sh`), rebuilds the CSVs (`scripts/build.py`) and commits them when they change, after a data check.
