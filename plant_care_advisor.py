class PlantCareAdvisor:
    def __init__(self):
        # Knowledge base: Rules for plant care
        self.rules = [
            # Rule 1: Over-watering symptoms
            {
                'conditions': {
                    'soil_moisture': 'wet',
                    'leaf_condition': 'yellowing',
                    'leaf_drop': True,
                    'new_growth': 'wilting'
                },
                'diagnosis': 'Over-watering',
                'recommendations': [
                    'Reduce watering frequency',
                    'Ensure proper drainage',
                    'Allow soil to dry between waterings',
                    'Check for root rot'
                ]
            },
            # Rule 2: Under-watering symptoms
            {
                'conditions': {
                    'soil_moisture': 'dry',
                    'leaf_condition': 'crispy',
                    'leaf_drop': True,
                    'new_growth': 'stunted'
                },
                'diagnosis': 'Under-watering',
                'recommendations': [
                    'Water more frequently',
                    'Water thoroughly until it drains from the bottom',
                    'Check soil moisture regularly',
                    'Consider a self-watering system'
                ]
            },
            # Rule 3: Low light
            {
                'conditions': {
                    'light_exposure': 'low',
                    'leaf_color': 'faded',
                    'growth': 'leggy',
                    'leaf_size': 'smaller than normal'
                },
                'diagnosis': 'Insufficient light',
                'recommendations': [
                    'Move to a brighter location',
                    'Rotate plant regularly',
                    'Consider grow lights',
                    'Clean leaves to maximize light absorption'
                ]
            },
            # Rule 4: Too much direct sunlight
            {
                'conditions': {
                    'light_exposure': 'direct',
                    'leaf_condition': 'scorched',
                    'leaf_color': 'brown edges',
                    'soil_dryness': 'fast'
                },
                'diagnosis': 'Too much direct sunlight',
                'recommendations': [
                    'Move to a location with bright, indirect light',
                    'Use sheer curtains to filter light',
                    'Monitor soil moisture more frequently',
                    'Check for signs of sunburn'
                ]
            },
            # Rule 5: Nutrient deficiency
            {
                'conditions': {
                    'leaf_color': 'yellowing between veins',
                    'growth': 'stunted',
                    'soil_quality': 'poor',
                    'fertilization': 'infrequent'
                },
                'diagnosis': 'Nutrient deficiency',
                'recommendations': [
                    'Apply balanced fertilizer',
                    'Consider soil testing',
                    'Use compost or organic matter',
                    'Follow recommended fertilization schedule'
                ]
            },
            # Rule 6: Pest infestation
            {
                'conditions': {
                    'leaf_condition': 'spots or holes',
                    'visible_pests': True,
                    'sticky_residue': True,
                    'webbing': 'present'
                },
                'diagnosis': 'Pest infestation',
                'recommendations': [
                    'Identify the pest type',
                    'Isolate affected plants',
                    'Use appropriate organic or chemical treatment',
                    'Improve air circulation',
                    'Regularly inspect plants'
                ]
            }
        ]

    def diagnose_plant(self, symptoms):
        """
        Diagnose plant issues based on provided symptoms
        """
        possible_issues = []
        
        # Check each rule against provided symptoms
        for rule in self.rules:
            match = True
            for condition, value in rule['conditions'].items():
                if condition not in symptoms or symptoms[condition] != value:
                    match = False
                    break
            
            if match:
                possible_issues.append({
                    'diagnosis': rule['diagnosis'],
                    'recommendations': rule['recommendations']
                })
        
        return possible_issues if possible_issues else [{
            'diagnosis': 'No specific issue identified',
            'recommendations': [
                'Monitor plant for changes',
                'Check growing conditions',
                'Ensure proper watering and lighting',
                'Consider consulting a local horticulturist'
            ]
        }]


def get_user_input():
    """
    Get plant symptoms from user input
    """
    print("\nPlant Care Advisor - Please answer the following questions about your plant's condition:")
    
    symptoms = {}
    
    # Basic information
    symptoms['plant_type'] = input("\nWhat type of plant is it? ")
    
    # Water-related questions
    print("\nWater-related symptoms:")
    symptoms['soil_moisture'] = input("Is the soil (wet/moist/dry)? ").lower()
    symptoms['leaf_condition'] = input("Describe leaf condition (normal/yellowing/crispy/spots or holes): ").lower()
    symptoms['leaf_drop'] = input("Is the plant dropping leaves? (yes/no): ").lower() == 'yes'
    symptoms['new_growth'] = input("Describe new growth (normal/wilting/stunted): ").lower()
    
    # Light-related questions
    print("\nLight-related symptoms:")
    symptoms['light_exposure'] = input("What's the light exposure? (low/medium/direct): ").lower()
    symptoms['leaf_color'] = input("Describe leaf color (normal/faded/yellowing between veins/brown edges): ").lower()
    
    # Growth and other factors
    print("\nGrowth and other factors:")
    symptoms['growth'] = input("How is the growth? (normal/stunted/leggy): ").lower()
    symptoms['soil_quality'] = input("Soil quality (good/poor): ").lower()
    symptoms['fertilization'] = input("How often do you fertilize? (regularly/infrequently/never): ").lower()
    symptoms['visible_pests'] = input("Can you see any pests? (yes/no): ").lower() == 'yes'
    symptoms['sticky_residue'] = input("Is there any sticky residue on leaves? (yes/no): ").lower() == 'yes'
    symptoms['webbing'] = input("Do you see any webbing? (yes/no): ").lower() == 'yes'
    
    return symptoms


def main():
    print("="*50)
    print("PLANT CARE ADVISOR EXPERT SYSTEM")
    print("="*50)
    
    advisor = PlantCareAdvisor()
    
    while True:
        # Get user input
        symptoms = get_user_input()
        
        # Get diagnosis
        results = advisor.diagnose_plant(symptoms)
        
        # Display results
        print("\n" + "="*50)
        print("DIAGNOSIS AND RECOMMENDATIONS")
        print("="*50)
        
        for issue in results:
            print(f"\nPossible issue: {issue['diagnosis']}")
            print("\nRecommendations:")
            for i, recommendation in enumerate(issue['recommendations'], 1):
                print(f"{i}. {recommendation}")
        
        # Ask if user wants to diagnose another plant
        another = input("\nWould you like to diagnose another plant? (yes/no): ").lower()
        if another != 'yes':
            print("\nThank you for using the Plant Care Advisor. Goodbye!")
            break


if __name__ == "__main__":
    main()
