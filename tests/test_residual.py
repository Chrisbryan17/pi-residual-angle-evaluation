import io,csv,math,pathlib,unittest
from residual_angle import correct_atan,correct_series
class ResidualTests(unittest.TestCase):
    def test_atan_identity(self):
        for i in range(1,1000):
            x=0.1+(2*math.pi-0.2)*i/1000
            self.assertLess(abs(correct_atan(x)-math.pi),3e-14)
    def test_series_error_bound(self):
        for i in range(101):
            x=2.0+2.0*i/100
            for terms in [1,2,3,5,10]:
                value,bound=correct_series(x,terms)
                self.assertLessEqual(abs(value-math.pi),bound+2e-15)
    def test_domain(self):
        for x in [0,1e-12,-1,2*math.pi,float('nan'),float('inf')]:
            with self.assertRaises(ValueError):correct_atan(x)
        for x in [0.5,6.0]:
            with self.assertRaises(ValueError):correct_series(x)
        for n in [0,-1,10001,1.5,True]:
            with self.assertRaises(ValueError):correct_series(3,n)
    def test_archive_summary_only(self):
        rows=list(csv.DictReader(io.StringIO((pathlib.Path(__file__).parents[1]/'archive/pi_defect_benchmark_full.csv').read_text())))
        winners={}
        for digits in sorted({int(r['digits']) for r in rows}):
            eligible=[r for r in rows if int(r['digits'])==digits]
            winners[digits]=min(eligible,key=lambda r:float(r['time_s']))['algorithm']
        self.assertEqual(winners,{100:'Defect-3',500:'AGM',1000:'AGM',5000:'AGM',10000:'AGM',20000:'AGM'})
if __name__=='__main__':unittest.main()
