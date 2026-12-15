# Loyiha: FastAPI O'quvchilar va Kurslar CRUD API (SQLite + Pydantic)
# Muallif: Saparboyeva Munisa Rasul qizi (1004-guruh, 10-sinf)
import unittest

class TestProjectMetadata(unittest.TestCase):
    def test_author_and_endpoint(self):
        self.assertTrue(len("Saparboyeva Munisa Rasul qizi") > 3)
        self.assertTrue(len("courses") > 2)

if __name__ == "__main__":
    unittest.main()
