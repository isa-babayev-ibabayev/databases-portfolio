# Module 07 — Final Project: MachineX

## Project Overview

MachineX helps the maintenance team at RICE & SHINE, a fictional industrial manufacturer, decide which machines to inspect first. The application connects five plants and 100 machines to a SQLite database containing hourly sensor readings, errors, failures and maintenance records from 2015.

A manager can start with a fleet-wide failure count. A technician can then select a plant, locate a machine on the factory floor, inspect its sensor history and check whether it needs maintenance.

## My Role and Responsibilities

I am Isa Babayev. My main responsibility was the extended web interface and its connection to the team's database. I worked on the management dashboard, machine explorer, sensor charts, factory views and maintenance screens. I kept the machine selection and reporting date consistent across views so that a technician could follow a warning back to the relevant readings.

The team supplied the shared schema, data import, SQL queries, predictive maintenance rules and database triggers. I integrated the two alert sources into the interface. An immediate alert refers to an individual reading outside a limit. The daily check-in compares the last 24 hours with a seven-day baseline. The interface keeps these sources separate so a technician can see why a machine appears in the queue.

| My contribution | Evidence in the team repository |
|---|---|
| Extended the original predictive maintenance application with analytical views, machine exploration and visualizations | [Interface implementation on my development branch](https://github.com/Emannual20/Databases-Final-Project-Repository/commit/0b3663f) |
| Connected the alert register and daily recommendations to their respective data sources | [Alert integration](https://github.com/Emannual20/Databases-Final-Project-Repository/commit/c1bc932) |
| Adapted layouts for phones and tablets and improved label readability | [Responsive layout changes](https://github.com/Emannual20/Databases-Final-Project-Repository/commit/eff7276) |
| Made the factory map the home page, added separate pins for the menu and filters, and restricted the technician view to assigned work | [Changes following group feedback](https://github.com/Emannual20/Databases-Final-Project-Repository/commit/2bf255d) |
| Made browser tests reproducible with a fresh database and variable response times | [Browser test changes](https://github.com/Emannual20/Databases-Final-Project-Repository/commit/06ecbbe) |

## Technologies and Development Tools

| Technology | Purpose in MachineX |
|---|---|
| HTML, CSS and JavaScript ES modules | Page layouts, responsive navigation and shared filters across views |
| Fetch API and JSON | Send filter parameters to the Python service and render the returned data |
| Python `http.server` and `sqlite3` | Handle HTTP requests and execute parameterized SQLite queries |
| SQLite and SQL | Join machines to plants, aggregate events and compute moving averages |
| Apache ECharts | Synchronize sensor charts and display measured values alongside trends |
| Tabulator | Sort and filter the machine inventory and select machines for comparison |
| Three.js and WebGL | Draw the interactive factory layout and associate selectable objects with machine IDs |
| FullCalendar | Display maintenance events for a selected period and technician |
| Playwright and Chrome | Check browser navigation, selection and access behavior |
| Git and GitHub | Review team changes and integrate the interface into the shared project |

## Interface Demonstration

I ran the [team application](https://github.com/Emannual20/Databases-Final-Project-Repository/tree/1a8e863) locally in the public reader role with a demonstration copy of the database. The reporting date is 31 March 2015. The charts use historical data and the demonstration replays readings to populate alerts.

### Fleet overview and machine selection

The management dashboard counts 11 machines with anomalies and four machines needing maintenance. Selecting a card opens the corresponding detail view.

![Fleet indicators and charts for failures by plant, machine type and component](screenshots/management-overview.png)

The factory map shows the location and machine count of each plant. Selecting a site opens its floor plan.

![Germany map with five selectable plants and colour-coded maintenance counts](screenshots/factory-map.png)

The explorer lets a technician filter the fleet by factory, machine type, priority or risk and select up to four machines for comparison.

![Machine explorer with sortable columns, condition labels and comparison checkboxes](screenshots/machine-explorer.png)

### Investigating machine 17 in Gütersloh

The 3D view highlights the selected machine in its production zone. I generated the schematic layout from database records. Selecting a bay carries its machine ID into the other views.

![Interactive 3D factory with Machining Centre 3 selected and its maintenance status visible](screenshots/factory-3d.png)

The machine page brings together readings, error counts, component failures and maintenance history. The last occurrence helps distinguish a recent problem from an older one.

![Machine 17 telemetry summary and event counts by error code and component](screenshots/machine-events.png)

The four charts share a time axis. Near the end of the week, vibration rises above the threshold while rotation falls. Zooming one chart updates the others.

![Hourly voltage, rotation, pressure and vibration for machine 17 with baselines and alert thresholds](screenshots/sensor-trends.png)

### From a warning to a maintenance plan

The 06:00 check-in lists five maintenance tasks and eight inspections. The dashboard counts four machines needing maintenance because machine 17 has two tasks, one for vibration and one for rotation. This distinction matters when assigning work.

![Daily check-in with maintenance and inspection queues and separate immediate alerts](screenshots/predictive-maintenance.png)

The ranking breaks each score into six contributing factors. The bar length helps prioritize inspections. It represents a weighted score, not a probability of failure.

![Risk ranking with stacked bars showing each factor’s contribution](screenshots/risk-ranking.png)

The calendar places recorded work, rule-based tasks and planned work on the same timeline. The reader can inspect the schedule and filter it by technician.

![March maintenance calendar with event categories and the planning panel](screenshots/maintenance-calendar.png)

## Database Integration

When I select machine 17 in the explorer and open its sensor history, the [sensor view](https://github.com/Emannual20/Databases-Final-Project-Repository/blob/1a8e863/UI/frontend/js/views/sensors.js) sends the machine ID, report date and time range through the [JavaScript API client](https://github.com/Emannual20/Databases-Final-Project-Repository/blob/1a8e863/UI/frontend/js/api.js). The Python [route handler](https://github.com/Emannual20/Databases-Final-Project-Repository/blob/1a8e863/UI/backend/industrial/routes.py) passes those parameters to the [telemetry query](https://github.com/Emannual20/Databases-Final-Project-Repository/blob/1a8e863/UI/backend/industrial/analytics.py#L224-L248).

The query binds the machine and time limits as `:m`, `:from` and `:to`. For hourly readings it includes an extra day before the display window so the first visible point has enough history for a 24-reading moving average. For longer periods, SQLite returns the minimum, mean and maximum for each interval. Displaying the range alongside the mean keeps short peaks visible.

The same distinction between reading and writing matters in [predictive maintenance](https://github.com/Emannual20/Databases-Final-Project-Repository/blob/1a8e863/UI/frontend/js/views/predictive.js). Opening the queue shows saved tasks and a preview. Recording tasks requires an explicit action with write permission. This gave me a practical way to apply parameter binding, aggregation and transaction boundaries to a maintenance decision.

## Personal Reflection

I learned to check what each chart counts before choosing how to display it. One machine can produce several alerts, so counting alert rows and counting affected machines give different answers. Keeping the selected date and machine consistent across views also made it easier to explain which readings supported a recommendation. My [Reflection 07](../Reflections/ref07.md) describes the design challenges and the changes I made after group feedback.

## Project Repository

[MachineX — Final Project Repository](https://github.com/Emannual20/Databases-Final-Project-Repository/tree/main)
