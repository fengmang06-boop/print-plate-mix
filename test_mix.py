"""Run with python -m unittest test_mix from the folder containing mix.py."""
import itertools
import subprocess
import sys
import unittest
from pathlib import Path
from mix import plate_options,solve,bounded_plan

class PlateTest(unittest.TestCase):
    def test_bounded_reference(self):
        # Enumerate every combination in a small window, independently of the solver.
        for a,b,c in itertools.product(range(1,6),range(1,6),range(1,4)):
            plates=[(a,5),(b,10),(c,7)]
            possible=[]
            for runs in itertools.product(*(range(1+16//n) for n,_ in plates)):
                i,j,k=runs
                possible.append((5*i+10*j+7*k,a*i+b*j+c*k,i+j+k))
            for order,cap in itertools.product(range(1,13),range(5)):
                expected=min((p for p in possible if order<=p[1]<=order+cap),default=None)
                plan=bounded_plan(order,plates,cap)
                if expected is None:
                    self.assertIsNone(plan)
                else:
                    made,total,runs=plan
                    self.assertEqual(expected,(total,made,sum(runs)))
                    self.assertEqual(sum(t*n for t,(n,_) in zip(runs,plates)),made)
                    self.assertEqual(sum(t*x for t,(_,x) in zip(runs,plates)),total)

    def test_spare_cost_and_ties(self):
        plates=[(4,550),(6,780)]
        self.assertIsNone(bounded_plan(15,plates))
        self.assertEqual(bounded_plan(15,plates,1),(16,2110,[1,2]))
        self.assertEqual(bounded_plan(15,plates+[(1,350)],1),(16,2110,[1,2,0]))
        self.assertEqual(bounded_plan(15,plates+[(1,190)],1),(15,2070,[2,1,1]))
        self.assertEqual(bounded_plan(5,[(3,150),(7,210)],1),(6,300,[2,0]))
        self.assertEqual(bounded_plan(5,[(3,150),(7,210)],2),(7,210,[0,1]))
        self.assertEqual(bounded_plan(4,[(2,40),(5,80)],1),(4,80,[2,0]))
        self.assertEqual(bounded_plan(4,[(2,40),(4,80)],1),(4,80,[0,1]))
        self.assertEqual(bounded_plan(10000,[(10001,3)],1),(10001,3,[1]))
        for cap in (-1,True,1.2,10001):
            with self.assertRaises(ValueError):
                bounded_plan(15,plates,cap)

    def test_spare_output(self):
        def cli(*args):
            return subprocess.run([sys.executable,str(Path(__file__).with_name('mix.py')),
                                   '15','4:550','6:780',*args],capture_output=True,text=True)
        r=cli('1:350','--max-extra','1')
        self.assertEqual(r.returncode,0)
        for s in ('Deliver 15 | Print 16 | Spares kept by shop: 1','141 cents',
                  'Exact fill: 2230 cents | Savings: 120 cents','Production cost: 2110 cents'):
            self.assertIn(s,r.stdout)
        self.assertIn('Exact fill unavailable',cli('--max-extra','1').stdout)
        for args in [('--max','1'),('--max-extra','0'),('--max-extra','-1'),
                     ('--max-extra','1.5'),('--max-extra','10001')]:
            r=cli(*args)
            self.assertEqual((r.returncode,r.stdout),(2,''))
            self.assertNotIn('Traceback',r.stderr)
        self.assertIsNone(bounded_plan(5,[(7,3)],1))

    def test_reference(self):
        for a,b,c in itertools.product(range(1,9),range(1,9),range(1,6)):
            plates=[(a,13),(b,17),(c,8)]
            # Independent enumeration, including duplicates and ties.
            found={}
            for i,j,k in itertools.product(*(range(1+30//n) for n,_ in plates)):
                q=i*a+j*b+k*c
                if 1<=q<=30:
                    pair=(13*i+17*j+8*k,i+j+k)
                    found[q]=min(pair,found.get(q,pair))
            for order in range(1,26):
                best,other=plate_options(order,plates)
                if order in found:
                    self.assertEqual(other,[])
                    plans=[(order,*best)]
                else:
                    self.assertIsNone(best)
                    lo=max((n for n in found if n<order),default=None)
                    hi=min(n for n in found if n>order)
                    self.assertEqual([x[0] for x in other],list(filter(None,[lo,hi])))
                    plans=other
                for n,cost,counts in plans:
                    self.assertEqual(sum(t*x for t,(x,_) in zip(counts,plates)),n)
                    self.assertEqual(sum(t*x for t,(_,x) in zip(counts,plates)),cost)
                    self.assertEqual((cost,sum(counts)),found[n])

    def test_limits_and_examples(self):
        self.assertEqual(plate_options(15,[(4,550),(6,780)]),(None,[(14,1880,[2,1]),(16,2110,[1,2])]))
        self.assertIsNone(solve(15,[(4,550),(6,780)]))
        self.assertEqual(solve(15,[(4,550),(6,780),(1,190)]),(2070,[2,1,1]))
        self.assertEqual(solve(14,[(1,190),(4,465),(6,630)]),(1560,[0,2,1]))
        self.assertEqual(solve(8,[(4,100),(8,200)]),(200,[0,1]))
        self.assertEqual(plate_options(10000,[(9999,2)]),(None,[(9999,2,[1])]))
        self.assertEqual(plate_options(1,[(10001,1)]),(None,[]))
        self.assertEqual(solve(10000,[(1,1)]),(10000,[10000]))

    def test_bad_data(self):
        for q,p in [(0,[(1,2)]),(True,[(1,2)]),(2,[]),(2,[(0,3)]),(5,[(4,2.2)]),
                    (10001,[(1,1)]),(8,[(5,-2)]),(2,[(1,1)]*33)]:
            with self.assertRaises(ValueError):
                solve(q,p)

    def test_no_silent_substitution(self):
        for args in [('15','4:550','6:780'),('14','4:x'),('14','5'),('14','1:2:3')]:
            r=subprocess.run([sys.executable,str(Path(__file__).with_name('mix.py')),*args],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
            self.assertNotIn('Traceback',r.stderr)
            if args[0]=='15':
                self.assertIn('16 parts cost 2110 cents',r.stderr)
                self.assertIn('14 parts cost 1880 cents',r.stderr)

if __name__=='__main__':
    unittest.main()
