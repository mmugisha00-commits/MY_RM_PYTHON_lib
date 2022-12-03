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


class Tolerance:
    
    #create list of symbols to be used in formula's
    (_G_G , _G_K , _G_GB , _G_GA , _G_KB , _G_KA , _T , _T_A , _T_B , _ES , _EI , _es , _ei , _N \
     , _D, _D_1, _D_2 , _i , _I  \
     , _I_B , _I_A , _P ,  _P_max , _P_min , _P_T  ) =  \
    sp.symbols('G_G ,G_K ,G_GB ,G_GA ,G_KB ,G_KA ,T ,T_A ,T_B ,ES ,EI ,es ,ei ,N ,D ,D_1 ,D_2 ,i ,I'\
               +',I_B ,I_A ,P ,P_max ,P_min ,P_T')
    
    #create dictionary of symbols to be used by help function
    listOfSymbols = {\
       _G_G:     'G_G         # [mm] Upper limit value'\
      ,_G_K:     'G_K         # [mm] Lower limit value'\
      ,_G_GB:    'G_GB        # [mm] Upper limit value Hole'\
      ,_G_GA:    'G_GA        # [mm] Upper limit value Shaft'\
      ,_G_KB:    'G_KB        # [mm] Lower limit value Hole'\
      ,_G_KA:    'G_KA        # [mm] Lower limit value Shaft'\
      ,_T:       'T           # [mm] tolerance field'\
      ,_T_A:     'T_A         # [mm] tolerance field Shaft'\
      ,_T_B:     'T_B         # [mm] tolerance field Hole'\
      ,_ES:      'ES          # [mm] Upper limit deviation Hole'\
      ,_EI:      'EI          # [mm] Lower limit deviation Hole'\
      ,_es:      'es          # [mm] Upper limit deviation Shaft'\
      ,_ei:      'ei          # [mm] Lower limit deviation Shaft'\
      ,_N:       'N           # [mm] Nominal value'\
      ,_D_1:     'D_1         # [mm] Lower limit of nominal tolerance'\
      ,_D_2:     'D_2         # [mm] Upper limit of nominal tolerance'\
      ,_D:       'D           # [mm] gemometrical average lower and upper limit nominal value: D = sqrt(D_1*D_2)'\
      ,_i:       'i           # [E-6m] Tolerance-Unit Shaft'\
      ,_I:       'I           # [E-6m] Tolerance-Unit Hole'\
      ,_I_B:     'I_B         # [mm] Efective diamter Hole '\
      ,_I_A:     'I_A         # [mm] Efective diameter Shaft'\
      ,_P:       'P           # [mm] fitting'\
      ,_P_max:   'P_max       # [mm] maximum clearance'\
      ,_P_min:   'P_min       # [mm] mimimum clearance'\
      ,_P_T:     'P_T         # [mm] fitting tolerance'\
          }
                    
        
    def __init__(self):
        
        # on initialisation all values will be set to their symbolic couterpart

        self.G_G=self._G_G
        self.G_K=self._G_K
        self.G_GB=self._G_GB
        self.G_GA=self._G_GA
        self.G_KB=self._G_KB
        self.G_KA=self._G_KA
        self.T=self._T
        self.T_A=self._T_A
        self.T_B=self._T_B
        self.ES=self._ES
        self.EI=self._EI
        self.es=self._es
        self.ei=self._ei
        self.N=self._N
        self.D=self._D
        self.D_1=self._D_1
        self.D_2=self._D_2
        self.i=self._i
        self.I=self._I
        self.I_B=self._I_B
        self.I_A=self._I_A
        self.P=self._P
        self.P_max=self._P_max
        self.P_min=self._P_min
        self.P_T=self._P_T        
      
                                  
                                  
    def CalcValue(self, MyExpression, G_G=None ,G_K=None ,G_GB=None ,G_GA=None ,G_KB=None ,G_KA=None ,T=None ,T_A=None \
                  ,T_B=None ,ES=None ,EI=None ,es=None ,ei=None ,N=None ,D=None ,i=None ,I=None\
                  ,I_B=None ,I_A=None ,P=None ,P_max=None ,P_min=None ,P_T=None ):
        """
        calculate specific values, 
        use this function when evaluating for multiple values
        MyExpression should be the specific expression to evaluate
        """

        values = {\
                   self._G_G:(G_G if G_G is not None else self.G_G)\
                  ,self._G_K:(G_K if G_K is not None else self.G_K)\
                  ,self._G_GB:(G_GB if G_GB is not None else self.G_GB)\
                  ,self._G_GA:(G_GA if G_GA is not None else self.G_GA)\
                  ,self._G_KB:(G_KB if G_KB is not None else self.G_KB)\
                  ,self._G_KA:(G_KA if G_KA is not None else self.G_KA)\
                  ,self._T:(T if T is not None else self.T)\
                  ,self._T_A:(T_A if T_A is not None else self.T_A)\
                  ,self._T_B:(T_B if T_B is not None else self.T_B)\
                  ,self._ES:(ES if ES is not None else self.ES)\
                  ,self._EI:(EI if EI is not None else self.EI)\
                  ,self._es:(es if es is not None else self.es)\
                  ,self._ei:(ei if ei is not None else self.ei)\
                  ,self._N:(N if N is not None else self.N)\
                  ,self._D:(D if D is not None else self.D)\
                  ,self._i:(i if i is not None else self.i)\
                  ,self._I:(I if I is not None else self.I)\
                  ,self._I_B:(I_B if I_B is not None else self.I_B)\
                  ,self._I_A:(I_A if I_A is not None else self.I_A)\
                  ,self._P:(P if P is not None else self.P)\
                  ,self._P_max:(P_max if P_max is not None else self.P_max)\
                  ,self._P_min:(P_min if P_min is not None else self.P_min)\
                  ,self._P_T:(P_T if P_T is not None else self.P_T)\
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
                               
    def E2_1A_HoleUpperLimVal(self):
        """ G_GB = N + ES """
        G_GB = self.N + self.ES
        return G_GB
    
    def E2_1A_ShaftUpperLimVal(self):
        """ G_GA = N + es """
        G_GA = self.N + self.es
        return G_GA
    
    def E2_2A_HoleLowerLimVal(self):
        """ G_KB = N + EI """
        G_KB = self.N + self.EI
        return G_KB
    
    def E2_2A_ShaftLowerLimVal(self):
        """ G_KA = N + ei """
        G_KA = self.N + self.ei
        return G_KA
    
    def E2_3A_Tolerance(self):
        """ T = G_G - G_K """
        T = self.G_G - self.G_K
        return T
    
    def E2_3B1_HoleTolerance(self):
        """ T_B = G_GB - G_KB """
        T_B = self.G_GB - self.G_KB
        return T_B
    
    def E2_3B2_HoleTolerance(self):
        """ T_B = ES - EI """
        T_B = self.ES - self.EI
        return T_B
    
    def E2_3C1_ShaftTolerance(self):
        """ T_A = G_GA - G_KA """
        T_A = self.G_GA - self.G_KA
        return T_A
    
    def E2_3C2_ShaftTolerance(self):
        """ T_A = es - ei """
        T_A = self.es - self.ei
        return T_A
    
    def E2_4A_ToleranceUnit(self):
        """ i = 0.45*D**(1/3) + 0.001*D 
            to be used for nominal values <= 500
        """
        i = 0.45*self.D**(1/3) + 0.001*self.D
        return i
    
    def E2_4B_ToleranceUnit(self):
        """ i = 0.004*D+2.1 
            to be used for numinal values 500 < N <= 3150 
        """
        i = 0.0004*self.D + 2.1
        return i
    
    def E2_4C_ToleranceGeometricAv(self):
        """ D = sqrt(D_1*D_2) """
        D = sp.sqrt(self.D_1*self.D_2)
        return D
    
    def E2_5A_FittingGeneral(self):
        """ P = I_B - I_A """
        P = self.I_B - self.I_A
        return P
    
    def E2_5B1_MaximumClearance(self):
        """ P_max = G_GB - G_KA """
        P_max = self.G_GB - self.G_KA
        return P_max
    
    def E2_5B2_MaximumClearance(self):
        """ P_max = ES - ei """
        P_max = self.ES - self.ei 
        return P_max
    
    def E2_5C1_MinimumClearance(self):
        """ P_max = G_KB - G_GA """
        P_min = self.G_KB - self.G_GA
        return P_min
    
    def E2_5C2_MinimumClearance(self):
        """ P_max = EI - es """
        P_min = self.EI - self.es 
        return P_min
    
    def E2_6A1_FittingTollerance(self):
        """ P_T = P_max - P_min """
        P_T = self.P_max - self.P_min
        return P_T

    def E2_6A2_FittingTollerance(self):
        """ P_T = (G_GB - G_GA) - (G_GK-G_GA) """
        P_T = (self.G_GB - self.G_GA) - (self.G_KB-self.G_GA)
        return P_T

    def E2_6B1_FittingTollerance(self):
        """ P_T = T_B + T_A """
        P_T = self.T_B - self.T_A
        return P_T

    def E2_6B2_FittingTollerance(self):
        """ P_T = (ES - EI) + (es - ei) """
        P_T = (self.ES - self.EI) + (self.es - self.ei)
        return P_T    