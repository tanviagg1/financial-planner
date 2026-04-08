Generate a PlantUML sequence diagram for this project and save it to `output/sequence_diagram.puml`.

Follow these steps:

1. Read the source files in `src/` and `main.py` to understand the full call flow.

2. Produce a PlantUML `@startuml` / `@enduml` diagram that captures:
   - All participants (User, main, load_data, csv_loader, loader, prices, analysis, advisor, report, yfinance, ollama)
   - The complete execution flow through `main()`: data loading → price fetching → analysis → AI advice → report generation
   - Branching logic (CSV path vs Excel path)
   - External service calls (yfinance, ollama)
   - Return values on arrows where meaningful

3. Write the `.puml` content to `output/sequence_diagram.puml` (create the `output/` directory if it does not exist).

4. Print the full PlantUML source to the console so the user can copy it directly.

5. Tell the user they can render it at https://www.plantuml.com/plantuml/uml/ or with a local PlantUML installation:
   `java -jar plantuml.jar output/sequence_diagram.puml`
