def generate_diet_plan(predictions):
    diet_plan = {}

    for prediction in predictions:

        disease = prediction["possible_condition"]

        if disease == "Anemia":
            diet_plan[disease] = {
                "foods_to_eat": [
                    "Spinach",
                    "Beetroot",
                    "Dates",
                    "Pomegranate",
                    "Red Meat",
                    "Eggs",
                    "Lentils"
                ],
                "foods_to_avoid": [
                    "Excess Tea",
                    "Excess Coffee"
                ]
            }

        elif disease == "Diabetes":
            diet_plan[disease] = {
                "foods_to_eat": [
                    "Oats",
                    "Brown Rice",
                    "Whole Grains",
                    "Vegetables",
                    "Nuts"
                ],
                "foods_to_avoid": [
                    "Sugary Drinks",
                    "Sweets",
                    "White Bread"
                ]
            }

        elif disease == "High Cholesterol":
            diet_plan[disease] = {
                "foods_to_eat": [
                    "Oats",
                    "Avocado",
                    "Fish",
                    "Nuts",
                    "Olive Oil"
                ],
                "foods_to_avoid": [
                    "Fried Foods",
                    "Processed Foods",
                    "Butter"
                ]
            }

        elif disease == "Vitamin B12 Deficiency":
            diet_plan[disease] = {
                "foods_to_eat": [
                    "Milk",
                    "Eggs",
                    "Fish",
                    "Chicken",
                    "Yogurt"
                ],
                "foods_to_avoid": []
            }

        elif disease == "Vitamin D Deficiency":
            diet_plan[disease] = {
                "foods_to_eat": [
                    "Salmon",
                    "Egg Yolks",
                    "Milk",
                    "Mushrooms"
                ],
                "foods_to_avoid": []
            }

        else:
            diet_plan[disease] = {
                "foods_to_eat": [
                    "Fresh Fruits",
                    "Vegetables",
                    "Whole Grains"
                ],
                "foods_to_avoid": [
                    "Highly Processed Foods"
                ]
            }

    return diet_plan