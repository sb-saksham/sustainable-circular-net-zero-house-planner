import asyncio
import json
from dotenv import load_dotenv
load_dotenv()

from utils.run_store import generate_run_id, save_run
from graphs.planner import planner
from schema.state import PlannerState
from schema.input import PlannerInput


async def main():
    planner_input = PlannerInput(location="Raipur",
        state="Chhattisgarh",
        city="Raipur",
        district="Raipur",
        land_area=5.0,
        soil="red loam",
        rainfall=1200.0,
        budget=1500000.0,
        goals=["food self sufficiency", "agroforestry", "rainwater harvesting"],
    )
    initial_state = PlannerState(input=planner_input)
    run_id = generate_run_id()
    result = await planner.ainvoke(initial_state)

    run_dir = save_run(run_id, planner_input, result)
    print(f"Run {run_id} complete. Output written to: {run_dir}")

if __name__ == "__main__":
    asyncio.run(main())
