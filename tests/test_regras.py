import unittest
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'game'))
import vale as v

class TestVale(unittest.TestCase):
    def test_finais(self):
        a=v.fresh()
        b=v.change(a,due=0)
        self.assertEqual(v.outcome(a),"partida")
        self.assertEqual(v.outcome(b),"casa")
        self.assertEqual(v.outcome(v.change(a,flag="venda")),"venda")
        self.assertEqual(v.outcome(v.change(a,rep=-9)),"exilio")
        self.assertEqual(v.outcome(v.change(b,flag="publico",rep=4)),"conselho")
        self.assertEqual(v.outcome(v.change(b,flag="oficina")),"oficina")
        for n in v.DATES:
            self.assertEqual(v.outcome(v.change(b,friend=n,love=12,pairs=[n])),"par")
    def test_escala(self):
        for day in range(1,31):
            for t in range(420,1500,15):
                s=v.change(v.fresh(),day=day,t=t)
                nomes=sum([v.roster(s,i) for i in range(6)],[])
                self.assertEqual(len(nomes),len(set(nomes)))
                self.assertLessEqual(max(len(v.roster(s,i)) for i in range(6)),8)
    def test_campanha_sem_bonus(self):
        s=v.change(v.fresh(),day=2)
        while s["day"]<=30:
            for l in (0,1):
                s=v.work(v.change(s,15,loc=l))
                self.assertFalse(v.income_ok(s))
            s=v.pay(s,400)
            if s["day"]==7:self.assertLessEqual(s["due"],306)
            s=v.sleep(s)
        self.assertEqual(s["due"],0)
        self.assertGreater(s["coins"],0)
    def test_limites(self):
        s=v.fresh()
        t=v.change(s,flag="xyz",money=2,rep=100,mood=-17,friend="Rosa",love=40)
        u=v.pay(t,20)
        self.assertEqual((u["rep"],u["mood"],u["coins"],u["due"],u["bond"]["Rosa"]),(10,-5,0,398,20))
        self.assertEqual(s,v.fresh())
    def test_calendario(self):
        s=v.change(v.fresh(),day=2,expect=("Davi",16))
        while s["day"]<16:
            self.assertFalse(v.flag(s,"gravidez"))
            s=v.sleep(s)
        self.assertTrue(v.flag(s,"gravidez"))
        self.assertEqual(v.clock(v.change(s,t=1470)),"00:30")
    def test_traje(self):
        for i in range(6):
            rates=[v.rates(v.change(v.fresh(),loc=i,dress=d))[1] for d in range(4)]
            self.assertEqual(max(rates)-min(rates),2)

if __name__=="__main__":unittest.main()
