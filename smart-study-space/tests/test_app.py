import unittest
import app as project

class ApiTests(unittest.TestCase):
    def setUp(self): self.client=project.app.test_client()
    def test_list_desks(self):
        response=self.client.get('/api/desks')
        self.assertEqual(response.status_code,200)
        data=response.get_json()
        self.assertEqual(data['summary']['total'],3)
        self.assertEqual(data['summary']['available']+data['summary']['occupied'],3)
    def test_invalid_desk(self):
        self.assertEqual(self.client.post('/api/desks/not-found/toggle').status_code,404)
    def test_toggle(self):
        first=self.client.post('/api/desks/desk-01/toggle')
        self.assertEqual(first.status_code,200)
        second=self.client.post('/api/desks/desk-01/toggle')
        self.assertNotEqual(first.get_json()['desk']['occupied'],second.get_json()['desk']['occupied'])
if __name__=='__main__':unittest.main()
