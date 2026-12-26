# Reflection 07 — Final Project: MachineX

## Take-away

**What do you want to remember? What would be your advice to your past self?**

As the interface owner and Pod C lead, I learned that a visually impressive application is not necessarily a technically reliable application. Every dashboard, chart and analytical result must accurately represent the underlying database. My advice to my past self would be to verify database integration from the beginning, document engineering decisions continuously and divide large implementations into smaller, more reviewable commits.

## What was good?

**Which measurement, circuit, or explanation worked well — and why?**

One of my most successful engineering decisions was keeping the extended MachineX application separate from the original team database while using the same `queries.sql` file for both interfaces. This allowed me to extend the application without modifying the original database structure.

The final project audit confirmed that all ten official queries returned identical results and that 51 out of 51 independent comparisons between the application and database results were correct. This demonstrated that the interface was not simply visually functional but also consistent with the underlying data.

## What was difficult?

**Where did you struggle? What was the root cause?**

One of the biggest technical challenges was integrating two different maintenance alert systems into the same application. The original uniqueness rule did not distinguish between alert sources, which prevented both systems from independently reporting an issue for the same machine.

I addressed this by implementing source-aware alert integration, allowing one active alert per source. This solution, documented in commit `dcefe57`, helped me understand how database constraints can directly influence application behaviour.

## Exploration and show stoppers

**Was there any good or fun “struggling” or exploration? Anything where you should reach out to peers or instructors?**

I particularly enjoyed developing interactive industrial visualizations using ECharts, Tabulator, FullCalendar and Three.js. Creating an interactive 3D factory representation from database information was an interesting opportunity to combine industrial engineering with software development.

I also implemented machine lifecycle and supply network visualizations, which were later removed from the interface following group feedback in favour of a simpler user experience. One remaining question for the team is agreeing on a consistent vibration alert threshold.

## Interaction with peers and instructors

**Who did you work with, what did you learn from them, and what did you give back?**

I worked with Rayan Slassi, whose initial interface and predictive maintenance algorithm provided the foundation for my extended application. I also integrated Aron's database-trigger-based alert system and collaborated with Sanjay on project integration.

I learned how independently developed database components, analytical algorithms and interfaces can be combined into a functional application. In return, I contributed an interactive interface that made the team's database operations and analytical results accessible and understandable to users.

## How did you verify AI suggestions?

**What did you ask an AI, and how did you check the answer against a datasheet, a measurement, a packet capture, or a live test? Where was it wrong?**

I used Claude Code to assist with interface implementation, alert integration, debugging and testing. One problem identified during verification was that cached analytical results could become outdated because the cache key did not account for database changes recorded in the write-ahead log.

Another issue involved conflicting alert rule identifiers. These problems were investigated through source-code inspection and automated regression tests, including `test_result_cache.py` and `test_team_alert_rules.py`.

The final audit reported 291 backend tests with one documented skip, alongside 21 successful browser tests out of 22. The remaining browser test passed when repeated independently. This reinforced my understanding that AI-generated code must be verified through actual execution and reproducible evidence.

## Help and extra work

**Who helped you, and was it valuable? Who did you help? Did you present, implement, make a PR, or fix something crucial for the class?**

Sanjay provided valuable assistance by restoring my interface implementation after files were lost during a merge, as documented in commit `dc8066b`. Rayan's initial implementation also helped establish the foundation for my work.

Beyond my primary interface responsibilities, I contributed database integration, authentication, role-based access, maintenance workflows and interface testing. My final interface implementation was integrated into the team repository through [Pull Request #12](https://github.com/Emannual20/Databases-Final-Project-Repository/pull/12).

This project strengthened my ability to connect database engineering, software development and practical industrial maintenance requirements.