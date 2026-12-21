import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from evaluator import evaluate_answer

class EvaluatorTests(unittest.TestCase):
    def test_empty(self):
        with self.assertRaises(ValueError):
            evaluate_answer('   ','Some answer', ['answer'])

    def test_full_reference(self):
        text='A process has its own address space and threads share memory.'
        result=evaluate_answer(text,text,['address space','share memory'])
        self.assertEqual(result['similarity_pct'],100.0)
        self.assertEqual(result['score'],100)

    def test_partial(self):
        result=evaluate_answer('Threads share memory.','Threads share memory and require locks.',['share memory','locks'])
        self.assertEqual(result['concept_coverage_pct'],50.0)
        self.assertEqual(result['missing'],['locks'])

    def test_boundary(self):
        result=evaluate_answer('Classification','class',['class'])
        self.assertEqual(result['found'],[])

if __name__=='__main__':unittest.main()
