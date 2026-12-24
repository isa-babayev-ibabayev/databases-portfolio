# Reflection 07 — MachineX

The [MachineX dashboard](../Module07/README.md) showed four machines needing maintenance, but the queue listed five tasks. Machine 17 appeared twice because two sensors triggered different recommendations. Working on these views taught me to decide what each row represents before choosing a chart or writing a label. A manager needs a count of distinct machines, while a technician needs to see each task.

The hardest part was keeping the same machine and reporting date in view as I moved between the factory, sensor charts and maintenance screens. I learned to check the time limits in the SQL as well as the labels on the chart. A reading taken after the morning check could explain a later failure, but it would have been unavailable to the technician making the morning decision.

Group feedback led me to put the factory map first and give the navigation and filter bars separate pins. That left more room for charts on smaller screens. I also learned to test what happens when someone opens a page. A technician should be able to inspect recommendations before deciding whether to record them.
