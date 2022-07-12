# -*- coding: utf-8 -*-
"""
Created on Sat Jun  4 09:59:51 2022

@author: u0032080
"""

import sympy as sp

(m_, mm_, N_, Nm_)=sp.symbols('m_, mm_, N_, Nm_')


b1 = 5 * mm_
b2 = 3 * N_
b3 = 8 * m_
b4 = 8 * 1E3 * mm_

t1 = b1 * b2
print(t1)

t2=t1.subs(sp.symbols('mm_'),1E-3*sp.symbols('m_'))
print(t2)

t3 = t1.evalf(subs={mm_:1E-3*m_})
print(t3)

t4 = t3.evalf(subs={N_*m_:Nm_})
print(t4)

t5 = b1 * b1
print(t5)

t6 = b4 - b1
print(t6)

t7 = b3 - b1
print(t7)
t7 = t7.evalf(subs={mm_:1E-3*m_})
print(t7)