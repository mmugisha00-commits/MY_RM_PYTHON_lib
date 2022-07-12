# -*- coding: utf-8 -*-
"""
Created on Sat Feb 26 15:44:00 2022

@author: u0032080
"""
# import the code
import sympy as sp
from Belt import Belt

# initialise a new object of type belt
b = Belt()



## example use to create equations to be evaluated
# create equation for mu__1
b.mu__1 = b.E16_1B_SetMu__1()
# create equation for F_t
b.F_t = b.E16_1_FrictionForce()
# set specific values for some of the belt properties
b.alpha = 38
b.F_N = 8
# calculate a specific value for F_N for a specific mu=0.5
r = b.CalcValue(b.F_t,mu=0.5)
print('\n first example')
print('r = ' + str(r))
print('b.F_t = ' + str(b.F_t))
print('\n\n')

b.MyHelp(b.F_t)

#demonstrate reshuffeling
expOut = b.ReOrderEquation('F_t', b.F_t, 'mu')
b.mu = expOut
print('\n Reordering equation')
sp.pprint(expOut)
b.F_t = 5*2
b.F_N = 0.3
r = b.CalcValue(b.mu)
print('\n\n')
print('calculation after reordering: r= ' + str(r))

b.MyHelp(b.mu)

## example direct evaluation, without intermediate functions
b.alpha = 38
b.F_N = 8
b.mu = 0.3
# calculate mu__1, this will become a value
b.mu__1 = b.E16_1B_SetMu__1()
# calculate F_t, this will become a value (needs to be elvalf to convert sin en pi)
b.F_t = b.E16_1_FrictionForce()
rr = b.F_t
print('\n second example')
print('r = ' + str(rr))
print('b.F_t = ' + str(b.F_t))




##### use lambdify to go from symbolic function to function !!!!! ######

#mooi voorbeeld van berkenen van een as    
# https://www.youtube.com/watch?v=bhUsIsJBUBY


    
    
    
    
    
    
    