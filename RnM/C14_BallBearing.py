# -*- coding: utf-8 -*-
"""
This folder will contain - for student's reference - expressions from Roloff & Matek. 
These expressions are only for internal use and e.g. for studying/answering the exam. 
These expressions may never and under no exception be distributed or shared to anyone else 
and serve only for the purpose of students that follow the KULeuven courses on dimensioning of machine parts 
By using these files you commit to adhering to this condition ! 
"""

import sympy as sp
from IPython.display import display


class BallBearing:
    
    #create list of symbols to be used in formula's
    (  _C , _P, _p , _f_L , _f_n , _n , _L_10 , _L_10h , _P_0 , _C_0 , _S_0 \
     , _X_0 , _F_r0 , _F_a0 , _Y_0 , _X , _F_r , _Y , _F_a\
     , _P_list , _n_list , _q_list , _n_m , _P_min , _P_max , _L_na , _a_1 , _a_ISO , _L_nah , _L_nahList \
     , _C_100 , _s_slag , _n_slag , _v_m , _v_list, _F_x , _F_y  ) =  \
    sp.symbols('C ,P, p ,f_L ,f_n ,n ,L_10 ,L_10h ,P_0 ,C_0 ,S_0 '\
               + ',X_0 ,F_r0 ,F_a0 ,Y_0 ,X ,F_r ,Y ,F_a'\
               + ',P_list ,n_list ,q_list ,n_m ,P_min ,P_max ,L_na ,a_1 ,a_ISO ,L_nah ,L_nahList '\
               + ',C_100 ,s_slag ,n_slag ,v_m ,v_list, F_x, F_y ')
    
    #create dictionary of symbols to be used by help function
    listOfSymbols = {\
      _C:       'C          # [kN] required dynamic load capacity '\
      ,_P:      'P          # [kN] dynamic load'\
      ,_p:      'p          # [] life expextancy exponent '
      ,_f_L:    'f_L        # [] standard dynamic load value {figure 14-35}'\
      ,_f_n:    'f_n        # [] speed factor {tabel 14-4'\
      ,_n:      'n          # [rpm] rotational speed'\
      ,_L_10:   'L_10       # [1E6 rotatons] nominal life expectency'\
      ,_L_10h:  'L_10h      # [h] nominal life expectancy'\
      ,_P_0:    'P_0        # [kN] equivalent static load'\
      ,_C_0:    'C_0        # [kN] static load bearing capacity'\
      ,_S_0:    'S_0        # [] static load bearing safety factor'\
      ,_X_0:    'X_0        # [] static radial load factor {tabel 14-3b}'\
      ,_F_r0:   'F_r0       # [kN] static radial load'\
      ,_F_a0:   'F_a0       # [kN] static axial load'\
      ,_Y_0:    'Y_0        # [] static axial load factor {tabel 14-3b}'\
      ,_X:      'X          # [] radial load factor {tabels 14-3a and 14-2}'\
      ,_F_r:    'F_r        # [kN] radial load'\
      ,_Y:      'Y          # [] axial load factor {tabels 14-3a and 14-2}'\
      ,_F_a:    'F_a        # [kN] axial load'\
      ,_P_list: 'P_list     # [kN] this is a LIST of numerical values of dynamic load'\
      ,_n_list: 'n_list     # [rpm] this is a LIST of numerical values of rotational speeds'\
      ,_q_list: 'q_list     # [%] this is a LIST of numerical values of % the specific load applies'\
      ,_n_m:    'n_m        # [rpm] this is the average rpm'\
      ,_P_min:  'P_min      # [kN] minimum dynamic load in case of linear load change'\
      ,_P_max:  'P_max      # [kN] maximum dynamic load in case of linear load change'\
      ,_L_na:   'L_na       # [1e6 revolutions] modified life expectancy'\
      ,_a_1:    'a_1        # [] break down probability factor {figure 13-19B}'\
      ,_a_ISO:  'a_ISO      # [] use condition factor {tabel 14-12}'\
      ,_L_nah:  'L_nah      # [h] modified life expectancy'\
      ,_L_nahList: 'L_nahList  # [h] this is a LIST of numerical values of the l_nah'\
      ,_C_100:  'C_100      # [kN] dynamic load factor with life expectancy of 100km'\
      ,_s_slag: 's_slag     # [m] stroke length'\
      ,_n_slag: 'n_slag     # [min-1] stroke frequency (dubbel strokes per min)'\
      ,_v_m:    'v_m        # [m/min] average speed '\
      ,_v_list: 'v_list     # [m/min] this is a LIST of numerical values ofaverage speeds'\
      ,_F_x:    'F_x        # [kN] load on the linear guide rail, x direction'\
      ,_F_y:    'F_y        # [kN] load on the linear guide rail, x direction'\
          }
                    
        
    def __init__(self):
        
        # on initialisation all values will be set to their symbolic couterpart

        self.C=self._C
        self.P=self._P
        self.p = self._p
        self.f_L=self._f_L
        self.f_n=self._f_n
        self.n=self._n
        self.L_10=self._L_10
        self.L_10h=self._L_10h
        self.P_0=self._P_0
        self.C_0=self._C_0
        self.S_0=self._S_0
        self.X_0=self._X_0
        self.F_r0=self._F_r0
        self.F_a0=self._F_a0
        self.Y_0=self._Y_0
        self.X=self._X
        self.F_r=self._F_r
        self.Y=self._Y
        self.F_a=self._F_a    
        self.P_list=self._P_list
        self.n_list=self._n_list
        self.q_list=self._q_list
        self.n_m=self._n_m
        self.P_min=self._P_min
        self.P_max=self._P_max
        self.L_na=self._L_na
        self.a_1=self._a_1
        self.a_ISO=self._a_ISO
        self.L_nah=self._L_nah
        self.L_nahList=self._L_nahList
        self.C_100=self._C_100
        self.s_slag=self._s_slag
        self.n_slag=self._n_slag
        self.v_m=self._v_m
        self.v_list=self._v_list
        self.F_x=self._F_x
        self.F_y=self._F_y        
      
                                  
                                  
    def CalcValue(self, MyExpression, C=None ,P=None ,p=None ,f_L=None ,f_n=None ,n=None \
                  ,L_10=None ,L_10h=None ,P_0=None ,C_0=None ,S_0=None ,X_0=None ,F_r0=None \
                  ,F_a0=None ,Y_0=None ,X=None ,F_r=None ,Y=None ,F_a=None \
                  ,P_list=None ,n_list=None ,q_list=None ,n_m=None ,P_min=None ,P_max=None \
                  ,L_na=None ,a_1=None ,a_ISO=None ,L_nah=None ,L_nahList=None \
                  ,C_100=None ,s_slag=None ,n_slag=None ,v_m=None ,v_list=None,F_x=None ,F_y=None):
        """
        calculate specific values, 
        use this function when evaluating for multiple values
        MyExpression should be the specific expression to evaluate
        """

        values = {\
                   self._C:(C if C is not None else self.C)\
                  ,self._P:(P if P is not None else self.P)\
                  ,self._p:(p if p is not None else self.p)
                  ,self._f_L:(f_L if f_L is not None else self.f_L)\
                  ,self._f_n:(f_n if f_n is not None else self.f_n)\
                  ,self._n:(n if n is not None else self.n)\
                  ,self._L_10:(L_10 if L_10 is not None else self.L_10)\
                  ,self._L_10h:(L_10h if L_10h is not None else self.L_10h)\
                  ,self._P_0:(P_0 if P_0 is not None else self.P_0)\
                  ,self._C_0:(C_0 if C_0 is not None else self.C_0)\
                  ,self._S_0:(S_0 if S_0 is not None else self.S_0)\
                  ,self._X_0:(X_0 if X_0 is not None else self.X_0)\
                  ,self._F_r0:(F_r0 if F_r0 is not None else self.F_r0)\
                  ,self._F_a0:(F_a0 if F_a0 is not None else self.F_a0)\
                  ,self._Y_0:(Y_0 if Y_0 is not None else self.Y_0)\
                  ,self._X:(X if X is not None else self.X)\
                  ,self._F_r:(F_r if F_r is not None else self.F_r)\
                  ,self._Y:(Y if Y is not None else self.Y)\
                  ,self._F_a:(F_a if F_a is not None else self.F_a)\
                  ,self._P_list:(P_list if P_list is not None else self.P_list)\
                  ,self._n_list:(n_list if n_list is not None else self.n_list)\
                  ,self._q_list:(q_list if q_list is not None else self.q_list)\
                  ,self._n_m:(n_m if n_m is not None else self.n_m)\
                  ,self._P_min:(P_min if P_min is not None else self.P_min)\
                  ,self._P_max:(P_max if P_max is not None else self.P_max)\
                  ,self._L_na:(L_na if L_na is not None else self.L_na)\
                  ,self._a_1:(a_1 if a_1 is not None else self.a_1)\
                  ,self._a_ISO:(a_ISO if a_ISO is not None else self.a_ISO)\
                  ,self._L_nah:(L_nah if L_nah is not None else self.L_nah)\
                  ,self._L_nahList:(L_nahList if L_nahList is not None else self.L_nahList)\
                  ,self._C_100:(C_100 if C_100 is not None else self.C_100)\
                  ,self._s_slag:(s_slag if s_slag is not None else self.s_slag)\
                  ,self._n_slag:(n_slag if n_slag is not None else self.n_slag)\
                  ,self._v_m:(v_m if v_m is not None else self.v_m)\
                  ,self._v_list:(v_list if v_list is not None else self.v_list)\
                  ,self._F_x:(F_x if F_x is not None else self.F_x)\
                  ,self._F_y:(F_y if F_y is not None else self.F_y)\
                      }
        
        r = MyExpression.evalf(subs = values)
        return(r)

    
    def ReOrderEquation(self, Lhand, ExpIn, Var2Ext):
        """
        Lhand: a text with the sympbol on the left hand side, written as a text e.g. 'F_t'
        ExpIn: the symbolic expression for the value on the left had side
        Var2Ext: a text with the name of the symbol to be extracted
        """
        # from the expression, create an equation
        Eq2Use = sp.Eq(sp.symbols(Lhand),ExpIn)
        # solve the equation for a given symbol
        Exp_result = sp.solve(Eq2Use,sp.symbols(Var2Ext))
        if len(Exp_result) != 1:
            raise Warning("!!! multiple symbolic solutions found !!! " + str(len(Exp_result)) + " answers found")
        else: 
            return Exp_result[0] 
        
    def MyHelp(self,Expression):
        display(Expression)
        for tt in Expression.free_symbols: print(self.listOfSymbols[tt])
                               
    def E14_1A_DynamicLoad(self):
        """ C = P * F_l / f_n """
        C = self.P *self.f_L / self.f_n
        return C
    
    def E14_1B_DynamicLoad(self):
        """ C = P *(60*n*L_10h/1e6)**(1/p) """
        C = self.P * (60*self.n*self.L_10h/1e6)**(1/self.p)
        return C
    
    def E14_2_StaticLoad(self):
        """ C_0 = P_0 * S_0 """
        C_0 = self.P_0 * self.S_0 
        return C_0
    
    def E14_3_StaticSafetyFactor(self):
        """ S_0 = C_0 / P_0 """
        S_0 = self.C_0 / self.P_0 
        return S_0
    
    def E14_4_EquivalentStaticLoad(self):
        """ P_0 = X_0 * F_r0 + Y_0 * F_a0 """
        P_0 = self.X_0 * self.F_r0 + self.Y_0 * self.F_a0
        return P_0
    
    def E14_5A1_NominalLifeExpetancy(self):
        """ L_10 = (C / P)**p """
        L_10 = (self.C / self.P)**self.p
        return L_10
    def E14_5A2_NominalLifeExpectancy(self):
        """ L_10h = 1e6*L_10/(60*n) """
        L_10h = 1e6*self.L_10/(60*self.n)
        return L_10h
    
    def E14_5B_standardDynamicLoadValue(self):
        """ f_L = C/ P * f_n """
        f_L = self.C / self.P * self.f_n
        return f_L
    
    def E14_6_EquivalentDynamicLoad(self):
        """ P = X * F_r + Y * F_a """
        P = self.X * self.F_r +  self.Y * self.F_a 

        return P
    
    def E14_7_CyclicLoad(self):
        """ P = ( sum(Pn**p*n/nm*qn/100))**(1/p)
        this function will not work when using symbolic expressions,
        a for loop will loop trhough the lists
        """
        P = 0 
        if self.P_list is list and self.n_list is list and self.q_list is list:
            for P_i, n_i, q_i in zip(self.P_list, self.n_list, self.q_list):
                P += (P_i**self.p) * n_i / self.n_m * q_i / 100
            P = P**(1/self.p)
        return P
    
    def E14_8_AverageSpeed(self):
        """ n_= sum (ni * qi /100)
        this function will not work when using symbolic expressions, 
        a for loop will loop through the lists
        """
        n_m = 0
        if self.n_list is list and self.q_list is list:
            for n_i, q_i in zip(self.n_list, self.q_list):
                n_m += n_i * q_i / 100
        return n_m
    
    def E14_9_CyclicLoad(self):
        """ P = ( sum(Pn**p*qn/100))**(1/p)
        this function will not work when using symbolic expressions,
        a for loop will loop through the lists
        """
        P = 0 
        if self.P_list is list and self.q_list is list:
            for P_i, q_i in zip(self.P_list, self.q_list):
                P += (P_i**self.p ) * q_i / 100
            P = P**(1/self.p)
        return P
    
    def E14_11A_ModifiedLifeExpectancy(self):
        """ L_na = a_1 * a_ISO * L_10 """
        L_na = self.a_1 * self.a_ISO * self.L_10
        return L_na
    
    def E14_11B_ModifiedLifeExpectancy(self):
        """ L_nah = a_1 * a_ISO * L_10h """
        L_nah = self.a_1 * self.a_ISO * self.L_10h
        return L_nah
    
    def E14_12_CyclicLoadL_nah(self):
        """ L_nah = 100 / (sum (qi/Lnahi))
        this function will not work when using symbolic expressions,
        a for loop will loop through the lists
        """
        L_nah = 0
        if self.L_nahList is list:
            for q_i, L_nah_i in zip(self.q_list, self.L_nahList):
                L_nah += q_i/L_nah_i
            L_nah = 100 / L_nah
        return L_nah
    
    def E14_13A_LinearSlideNominalLifeExpectancy(self):
        """ L_10 = (C_100 / P)**p * 1E5 """
        L_10 = (self.C_100 / self.P )**self.P * 1e5
        return L_10
    
    def E14_13B1_LinearSlideNominaLifeExpectancy(self):
        """ L_10h = L_10 / ( 2 * s_slag * n_slag * 60) """
        L_10h = self.L_10 / (2 * self.s_slag * self.n_slag * 60)
        return L_10h
    
    def E14_13B2_LinearSlideNominaLifeExpectancy(self):
        """ L_10h = L_10 / ( 60 * v_m) """
        L_10h = self.L_10 / (60 * self.v_m)
        return L_10h
    
    def E14_14_LinearSlideEquivalentLoad(self):
        """ P = abs(F_x) + abs(F_y) """
        P = sp.Abs(self.F_x) + sp.Abs(self.F_y)
        return P
        
    def E14_15_LinearSlideDynamicLoad(self):
        """ P = (sum (abs(P)**1/p * vi/v_m *q_i / 100))
        this function will not work when using symbolic expressions,
        a for loop will loop through the lists
        """
        P = 0
        if self.v_list is list and self.q_list is list:
            for P_i, v_i, q_i in zip(self.P_list, self.v_list, self.q_list):
                P += ((sp.Abs(P_i))**self.p) * sp.Abs(v_i) / self.v_m * q_i / 100 
            P = P**(1/self.p)
        return P
    
    def E14_16_LinearSlideAverageSpeed(self):
        """ v_m  = sum (abs(v_i)*q_1/100)
        this function will not work when using symbolic expressions,
        a for loop will loop through the lists
        """        
        v_m = 0
        if self.v_list is list and self.q_list is list:
            for v_i, q_i in zip(self.v_list, self.q_list):
                v_m += sp.Abs(v_i) * q_i / 100
        return v_m
    
    def E14_17_LinearSlideSafetyFactor(self):
        """ S_0 = C_0 / P_0 """
        S_0 = self.C_0 / self.P_0 
        return S_0
        