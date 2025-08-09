import unittest
from plant_care_advisor import PlantCareAdvisor

class TestPlantCareAdvisor(unittest.TestCase):
    def setUp(self):
        """Set up the test case with a new PlantCareAdvisor instance"""
        self.advisor = PlantCareAdvisor()
    
    def test_over_watering_diagnosis(self):
        """Test diagnosis for over-watered plant"""
        symptoms = {
            'soil_moisture': 'wet',
            'leaf_condition': 'yellowing',
            'leaf_drop': True,
            'new_growth': 'wilting'
        }
        
        results = self.advisor.diagnose_plant(symptoms)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['diagnosis'], 'Over-watering')
        self.assertIn('Reduce watering frequency', results[0]['recommendations'])
    
    def test_under_watering_diagnosis(self):
        """Test diagnosis for under-watered plant"""
        symptoms = {
            'soil_moisture': 'dry',
            'leaf_condition': 'crispy',
            'leaf_drop': True,
            'new_growth': 'stunted'
        }
        
        results = self.advisor.diagnose_plant(symptoms)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['diagnosis'], 'Under-watering')
        self.assertIn('Water more frequently', results[0]['recommendations'])
    
    def test_low_light_diagnosis(self):
        """Test diagnosis for plant with insufficient light"""
        symptoms = {
            'light_exposure': 'low',
            'leaf_color': 'faded',
            'growth': 'leggy',
            'leaf_size': 'smaller than normal'
        }
        
        results = self.advisor.diagnose_plant(symptoms)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['diagnosis'], 'Insufficient light')
        self.assertIn('Move to a brighter location', results[0]['recommendations'])
    
    def test_pest_infestation_diagnosis(self):
        """Test diagnosis for pest infestation"""
        symptoms = {
            'leaf_condition': 'spots or holes',
            'visible_pests': True,
            'sticky_residue': True,
            'webbing': 'present'
        }
        
        results = self.advisor.diagnose_plant(symptoms)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['diagnosis'], 'Pest infestation')
        self.assertIn('Identify the pest type', results[0]['recommendations'])
    
    def test_multiple_issues(self):
        """Test diagnosis when multiple issues are present"""
        symptoms = {
            'soil_moisture': 'wet',
            'leaf_condition': 'yellowing',
            'leaf_drop': True,
            'new_growth': 'wilting',
            'light_exposure': 'low',
            'leaf_color': 'faded',
            'growth': 'leggy',
            'leaf_size': 'smaller than normal'
        }
        
        results = self.advisor.diagnose_plant(symptoms)
        self.assertGreater(len(results), 1)
        diagnoses = [result['diagnosis'] for result in results]
        self.assertIn('Over-watering', diagnoses)
        self.assertIn('Insufficient light', diagnoses)
    
    def test_no_issues_found(self):
        """Test when no specific issues are found"""
        symptoms = {
            'soil_moisture': 'moist',
            'leaf_condition': 'normal',
            'leaf_drop': False,
            'new_growth': 'normal'
        }
        
        results = self.advisor.diagnose_plant(symptoms)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]['diagnosis'], 'No specific issue identified')


if __name__ == '__main__':
    unittest.main()
