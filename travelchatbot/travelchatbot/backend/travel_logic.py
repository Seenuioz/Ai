class TravelPlanner:
    """
    Applies rule-based travel logic
    """

    def suggest_plan(self, budget: int, days: int, location: str):
        plan = {
            "location": location,
            "days": days,
            "budget": budget,
            "plan": []
        }

        daily_budget = budget // days

        for day in range(1, days + 1):
            day_plan = {
                "day": day,
                "activities": []
            }

            if daily_budget > 5000:
                day_plan["activities"].append("Luxury sightseeing")
                day_plan["activities"].append("Fine dining")
            elif daily_budget > 2000:
                day_plan["activities"].append("Standard sightseeing")
                day_plan["activities"].append("Local food tour")
            else:
                day_plan["activities"].append("Budget sightseeing")
                day_plan["activities"].append("Street food")

            plan["plan"].append(day_plan)

        return plan

    def estimate_cost(self, location: str):
        """
        Rough cost estimation
        """
        cost_map = {
            "goa": 3000,
            "manali": 2500,
            "delhi": 2000
        }

        return cost_map.get(location.lower(), 2500)


planner = TravelPlanner()